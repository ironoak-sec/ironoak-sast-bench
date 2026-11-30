#!/usr/bin/env python3
"""Universal SARIF 2.1.0 SAST benchmark evaluator for ironoak-sast-bench.

Loads ground-truth cases across all 7 tracks covering all 18 Ironoak languages:
  - ironoak_challenge : Multi-file cross-module / secondary-parse / bitmask-sanitizer suite (MIT)
  - ironoak_polyglot  : 15-language balanced TP/FP suite covering all non-Java/Py/C Ironoak modes (MIT)
  - castle_c250       : Peer-reviewed CASTLE-C250 C benchmark across 25 CWEs (MIT)
  - owasp_python      : Official OWASP BenchmarkPython (when fetched via fetch_corpora.py)
  - owasp_java        : Official OWASP BenchmarkJava (when fetched via fetch_corpora.py)
  - batou_cve         : Paired real-world CVEs (vuln vs. safe) from turenlabs/batou (MIT; in-sample for Batou)
  - batou_bench       : Polyglot OWASP-style benchmark (7 languages) from turenlabs/batou (MIT; in-sample for Batou)

Scores any SARIF 2.1.0 report with Strict CWE-Aware and Detection-Only metrics:
  TP, FP, TN, FN, TPR (Recall), FPR, Precision, F1, and Youden's Index (J = TPR - FPR),
reporting both All-Track Overall and Strictly Independent Overall (excluding
in-sample Batou tracks) to prevent benchmark bias.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

# Tracks strictly independent of every evaluated SAST tool's own test suite
INDEPENDENT_TRACKS: set[str] = {
    "owasp_java",
    "owasp_python",
    "benchproctor",
    "juliet_csharp",
    "castle_c250",
    "kics_hcl",
    "kics_json",
    "kics_yaml",
    "kics_dockerfile",
    "juliet_php_only",
    "rustsec_toml",
    "compiled_asm",
    "dompurify_html",
    "libinjection_sql",
    "ironoak_polyglot",
    "ironoak_challenge",
    "ironoak_kotlin",
    "ironoak_swift",
    "ironoak_dockerfile",
    "ironoak_aws_cdk",
}

# Tracks authored by Ironoak (neutral while Ironoak SAST does not exist; must be isolated once Ironoak SAST is scored)
SELF_AUTHORED_TRACKS: set[str] = {
    "ironoak_polyglot",
    "ironoak_challenge",
    "ironoak_kotlin",
    "ironoak_swift",
    "ironoak_dockerfile",
    "ironoak_aws_cdk",
}

# Paired Infrastructure-as-Code & container tracks evaluated with paired-differential scoring
PAIRED_IAC_TRACKS: set[str] = {
    "kics_hcl",
    "kics_json",
    "kics_yaml",
    "kics_dockerfile",
    "ironoak_dockerfile",
    "ironoak_aws_cdk",
}

# Canonical CWE equivalence families (matching OWASP Benchmark + MITRE CWE parent/child relations)
CWE_FAMILIES: dict[str, set[str]] = {
    "sqli": {"89", "564", "943"},
    "cmdi": {"77", "78", "88", "94"},
    "xss": {"79", "80", "83", "87", "116"},
    "pathtraver": {"22", "23", "36", "73", "98", "99"},
    "ssrf": {"918"},
    "deser": {"502"},
    "crypto": {
        "208", "295", "298", "299", "311", "312", "316", "319", "325", "326", "327",
        "328", "329", "330", "338", "345", "347", "350", "358", "385", "757",
        "759", "760", "916", "924",
    },
    "hash": {"327", "328", "759", "760", "916"},
    "weakrand": {"330", "338"},
    "xxe": {"611", "776"},
    "ldapi": {"90"},
    "xpathi": {"91", "643"},
    "codei": {"94", "95", "96", "470", "917"},
    "redirect": {"601"},
    "trustbound": {"501"},
    "securecookie": {"614", "1004", "1275"},
    "auth": {"287", "288", "306", "307", "521", "613", "620", "639", "1390"},
    "logging": {"532", "778", "779"},
    "infoleak": {"200", "201", "209", "497", "526", "530", "668", "922"},
    "vuln_dep": {"829", "1104", "1329", "1357", "1395"},
    "misconfig": {
        "16", "20", "155", "250", "266", "269", "276", "280", "281", "282",
        "284", "285", "286", "353", "377", "440", "451", "477", "552", "573", "602",
        "610", "653", "664", "665", "668", "693", "694", "695", "697", "706",
        "710", "732", "800", "807", "862", "863", "912", "913", "923", "926", "927", "942",
        "1021", "1022", "1099", "1188", "1269",
    },
    "redos": {"1333", "400"},
    "proto": {"1321", "915"},
    "secrets": {"256", "259", "321", "522", "798"},
    "memory": {"119", "120", "121", "122", "125", "126", "134", "190", "401", "415", "416", "457", "476", "761", "787", "788", "822", "843"},
    "reliability": {
        "253", "362", "369", "390", "400", "404", "406", "410", "459", "460",
        "617", "628", "674", "682", "703", "754", "758", "770", "799", "835",
        "1041",
    },
    "header": {"113", "444"},
    "loginjection": {"117"},
    "ssti": {"94", "1336"},
    "csrf": {"352"},
}

CATEGORY_ALIASES = {
    "pathtrav": "pathtraver",
    "path_traversal": "pathtraver",
    "traversal": "pathtraver",
    "command_injection": "cmdi",
    "sql_injection": "sqli",
    "deserialize": "deser",
    "deserialization": "deser",
    "eval": "codei",
    "code_injection": "codei",
    "codeinj": "codei",
    "include": "pathtraver",
    "weak_crypto": "crypto",
    "weak_hash": "hash",
    "open_redirect": "redirect",
    "prototype_pollution": "proto",
    "rce": "codei",
    "injection": "codei",
    "nosqli": "sqli",
    "headeri": "header",
    "formatstr": "memory",
    "bufover": "memory",
    "buffer_overread": "memory",
    "uninit_variable": "memory",
    "uaf": "memory",
    "intover": "memory",
    "hardcoded": "secrets",
}

CWE_RE = re.compile(r"CWE[-_]?(\d+)", re.IGNORECASE)


def normalize_cwe_num(raw: str) -> str:
    m = re.search(r"(\d+)", str(raw))
    if not m:
        return ""
    return m.group(1).lstrip("0") or "0"


def infer_family(category: str, cwe_num: str) -> str:
    cat = CATEGORY_ALIASES.get(category.lower().strip(), category.lower().strip())
    if cat in CWE_FAMILIES:
        return cat
    for fam, nums in CWE_FAMILIES.items():
        if cwe_num in nums:
            return fam
    return cat or f"cwe-{cwe_num}"


def load_ironoak_challenge() -> list[dict[str, Any]]:
    manifest_p = ROOT / "corpora" / "ironoak_challenge" / "manifest.json"
    if not manifest_p.exists():
        return []
    data = json.loads(manifest_p.read_text(encoding="utf-8"))
    out = []
    for c in data["cases"]:
        cwe_num = normalize_cwe_num(c["cwe"])
        out.append({
            "id": c["id"],
            "track": "ironoak_challenge",
            "tier": c["tier"],
            "language": c["language"],
            "expected_vulnerable": bool(c["expected_vulnerable"]),
            "cwe": cwe_num,
            "cwe_family": infer_family(c["cwe_family"], cwe_num),
            "match_paths": [c["target_file"]] + [f for f in c["files"] if f != c["target_file"]],
            "primary_path": c["target_file"],
            "description": c["description"],
        })
    return out


def load_batou_cve() -> list[dict[str, Any]]:
    cve_root = ROOT / "corpora" / "batou" / "cve"
    if not cve_root.is_dir():
        return []
    lang_map = {
        "gocve-bench": "go",
        "javacve-bench": "java",
        "jscve-bench": "javascript",
        "phpcve-bench": "php",
        "pycve-bench": "python",
    }
    cases = []
    for suite_dir in sorted(cve_root.iterdir()):
        if not suite_dir.is_dir() or suite_dir.name not in lang_map:
            continue
        lang = lang_map[suite_dir.name]
        for case_dir in sorted(suite_dir.iterdir()):
            exp_p = case_dir / "expected.json"
            if not case_dir.is_dir() or not exp_p.exists():
                continue
            meta = json.loads(exp_p.read_text(encoding="utf-8"))
            cwe_num = normalize_cwe_num(meta.get("cwe", ""))
            fam = infer_family(meta.get("category", ""), cwe_num)
            cve_id = meta.get("cve", case_dir.name)
            for variant, is_vuln in [("vuln", True), ("safe", False)]:
                vdir = case_dir / variant
                if not vdir.is_dir():
                    continue
                files = sorted(
                    p.relative_to(ROOT).as_posix()
                    for p in vdir.rglob("*")
                    if p.is_file()
                )
                if not files:
                    continue
                cases.append({
                    "id": f"batou_cve/{lang}/{cve_id}/{variant}",
                    "track": "batou_cve",
                    "tier": "real_cve",
                    "language": lang,
                    "expected_vulnerable": is_vuln,
                    "cwe": cwe_num,
                    "cwe_family": fam,
                    "match_paths": files,
                    "primary_path": files[0],
                    "description": f"{cve_id} ({variant}): {meta.get('description', '')[:140]}",
                })
    return cases


def load_batou_bench() -> list[dict[str, Any]]:
    bench_root = ROOT / "corpora" / "batou" / "bench"
    if not bench_root.is_dir():
        return []
    ext_map = {
        "c": ".c",
        "cpp": ".cpp",
        "csharp": ".cs",
        "go": ".go",
        "javascript": ".js",
        "php": ".php",
        "rust": ".rs",
    }
    cases = []
    for lang_dir in sorted(bench_root.iterdir()):
        if not lang_dir.is_dir() or lang_dir.name not in ext_map:
            continue
        lang = lang_dir.name
        csv_p = lang_dir / "expectedresults.csv"
        if not csv_p.exists():
            continue
        with csv_p.open(encoding="utf-8") as f:
            for row in csv.reader(f):
                if not row or row[0].startswith("#") or len(row) < 4:
                    continue
                test_name, category, real_vuln, cwe_raw = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip()
                fpath = lang_dir / f"{test_name}{ext_map[lang]}"
                if not fpath.exists():
                    continue
                rel = fpath.relative_to(ROOT).as_posix()
                cwe_num = normalize_cwe_num(cwe_raw)
                cases.append({
                    "id": f"batou_bench/{lang}/{test_name}",
                    "track": "batou_bench",
                    "tier": "owasp_polyglot",
                    "language": lang,
                    "expected_vulnerable": real_vuln.lower() == "true",
                    "cwe": cwe_num,
                    "cwe_family": infer_family(category, cwe_num),
                    "match_paths": [rel],
                    "primary_path": rel,
                    "description": f"Batou OWASP-style {lang} {category} (CWE-{cwe_num})",
                })
    return cases


def load_owasp_python() -> list[dict[str, Any]]:
    owasp_root = ROOT / "corpora" / "external" / "owasp-benchmark-python"
    csv_p = owasp_root / "expectedresults-0.1.csv"
    if not csv_p.exists():
        return []
    cases = []
    with csv_p.open(encoding="utf-8") as f:
        for row in csv.reader(f):
            if not row or row[0].startswith("#") or len(row) < 4:
                continue
            test_name, category, real_vuln, cwe_raw = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip()
            fpath = owasp_root / "testcode" / f"{test_name}.py"
            if not fpath.exists():
                continue
            rel = fpath.relative_to(ROOT).as_posix()
            cwe_num = normalize_cwe_num(cwe_raw)
            cases.append({
                "id": f"owasp_python/{test_name}",
                "track": "owasp_python",
                "tier": "owasp_official",
                "language": "python",
                "expected_vulnerable": real_vuln.lower() == "true",
                "cwe": cwe_num,
                "cwe_family": infer_family(category, cwe_num),
                "match_paths": [rel],
                "primary_path": rel,
                "description": f"OWASP BenchmarkPython {category} (CWE-{cwe_num})",
            })
    return cases


def load_owasp_java() -> list[dict[str, Any]]:
    owasp_root = ROOT / "corpora" / "external" / "owasp-benchmark-java"
    csv_files = sorted(owasp_root.glob("expectedresults-*.csv")) if owasp_root.is_dir() else []
    if not csv_files:
        return []
    csv_p = csv_files[-1]
    java_dir = owasp_root / "src" / "main" / "java" / "org" / "owasp" / "benchmark" / "testcode"
    cases = []
    with csv_p.open(encoding="utf-8") as f:
        for row in csv.reader(f):
            if not row or row[0].startswith("#") or len(row) < 4:
                continue
            test_name, category, real_vuln, cwe_raw = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip()
            fpath = java_dir / f"{test_name}.java"
            if not fpath.exists():
                continue
            rel = fpath.relative_to(ROOT).as_posix()
            cwe_num = normalize_cwe_num(cwe_raw)
            cases.append({
                "id": f"owasp_java/{test_name}",
                "track": "owasp_java",
                "tier": "owasp_official",
                "language": "java",
                "expected_vulnerable": real_vuln.lower() == "true",
                "cwe": cwe_num,
                "cwe_family": infer_family(category, cwe_num),
                "match_paths": [rel],
                "primary_path": rel,
                "description": f"OWASP BenchmarkJava {category} (CWE-{cwe_num})",
            })
    return cases


def load_ironoak_polyglot() -> list[dict[str, Any]]:
    manifest_p = ROOT / "corpora" / "ironoak_polyglot" / "manifest.json"
    if not manifest_p.exists():
        return []
    data = json.loads(manifest_p.read_text(encoding="utf-8"))
    out = []
    for c in data["cases"]:
        cwe_num = normalize_cwe_num(c["cwe"])
        out.append({
            "id": c["id"],
            "track": "ironoak_polyglot",
            "tier": c.get("tier", "polyglot_independent"),
            "language": c["language"],
            "expected_vulnerable": bool(c["expected_vulnerable"]),
            "cwe": cwe_num,
            "cwe_family": infer_family(c["cwe_family"], cwe_num),
            "match_paths": [c["target_file"]] + [f for f in c["files"] if f != c["target_file"]],
            "primary_path": c["target_file"],
            "description": c["description"],
        })
    return out


def load_castle_c250() -> list[dict[str, Any]]:
    meta_p = ROOT / "corpora" / "castle_c250" / "CASTLE-C250.json"
    if not meta_p.exists():
        return []
    data = json.loads(meta_p.read_text(encoding="utf-8"))
    out = []
    for t in data.get("tests", []):
        fname = t["name"]
        fpath = ROOT / "corpora" / "castle_c250" / "CASTLE-C250" / fname
        if not fpath.exists():
            continue
        rel = fpath.relative_to(ROOT).as_posix()
        cwe_num = normalize_cwe_num(str(t["cwe"]))
        out.append({
            "id": f"castle_c250/{t.get('id', fname)}",
            "track": "castle_c250",
            "tier": "castle_academic",
            "language": "c",
            "expected_vulnerable": bool(t["vulnerable"]),
            "cwe": cwe_num,
            "cwe_family": infer_family("", cwe_num),
            "match_paths": [rel],
            "primary_path": rel,
            "description": f"CASTLE-C250 {fname} (CWE-{cwe_num}): {t.get('description', '')[:120]}",
        })
    return out


def load_benchproctor() -> list[dict[str, Any]]:
    bp_root = ROOT / "corpora" / "external" / "benchproctor" / "Benchmarks" / "standalone"
    if not bp_root.is_dir():
        return []
    ext_map = {
        "bash": ".sh",
        "c": ".c",
        "cpp": ".cpp",
        "go": ".go",
        "java": ".java",
        "javascript": ".js",
        "php": ".php",
        "python": ".py",
        "ruby": ".rb",
        "rust": ".rs",
        "typescript": ".ts",
    }
    cases = []
    for lang, ext in sorted(ext_map.items()):
        lang_dir = bp_root / lang
        if not lang_dir.is_dir():
            continue
        for csv_p in sorted(lang_dir.rglob("expectedresults-*.csv")):
            fw_dir = csv_p.parent
            fw = fw_dir.name
            tc_dir = fw_dir / "testcode"
            if not tc_dir.is_dir():
                continue
            with csv_p.open(encoding="utf-8") as f:
                for row in csv.reader(f):
                    if not row or row[0].startswith("#") or len(row) < 4:
                        continue
                    test_name, category, real_vuln, cwe_raw = (
                        row[0].strip(),
                        row[1].strip(),
                        row[2].strip(),
                        row[3].strip(),
                    )
                    # Java uses BenchmarkTest00001.java; other languages use benchmark_test_00001.<ext>
                    fpath = tc_dir / f"{test_name}{ext}"
                    if not fpath.exists():
                        m = re.match(r"BenchmarkTest(\d+)$", test_name)
                        if m:
                            fpath = tc_dir / f"benchmark_test_{m.group(1)}{ext}"
                    if not fpath.exists():
                        continue
                    rel = fpath.relative_to(ROOT).as_posix()
                    cwe_num = normalize_cwe_num(cwe_raw)
                    cases.append({
                        "id": f"benchproctor/{lang}/{fw}/{test_name}",
                        "track": "benchproctor",
                        "tier": "benchproctor_frameworks",
                        "language": lang,
                        "expected_vulnerable": real_vuln.lower() == "true",
                        "cwe": cwe_num,
                        "cwe_family": infer_family(category, cwe_num),
                        "match_paths": [rel],
                        "primary_path": rel,
                        "description": f"BenchProctor {lang}/{fw} {category} (CWE-{cwe_num})",
                    })
    return cases


def load_juliet_csharp() -> list[dict[str, Any]]:
    manifest_p = ROOT / "corpora" / "external" / "juliet-csharp-split" / "manifest.json"
    if not manifest_p.exists():
        return []
    data = json.loads(manifest_p.read_text(encoding="utf-8"))
    out = []
    for c in data["cases"]:
        cwe_num = normalize_cwe_num(c["cwe"])
        out.append({
            "id": c["id"],
            "track": "juliet_csharp",
            "tier": "juliet_nist",
            "language": "csharp",
            "expected_vulnerable": bool(c["expected_vulnerable"]),
            "cwe": cwe_num,
            "cwe_family": infer_family(c["cwe_family"], cwe_num),
            "match_paths": [c["target_file"]],
            "primary_path": c["target_file"],
            "description": c["description"],
        })
    return out


def load_prepared_suite(suite_name: str) -> list[dict[str, Any]]:
    manifest_p = ROOT / "corpora" / "external" / "prepared" / suite_name / "manifest.json"
    if not manifest_p.exists():
        return []
    data = json.loads(manifest_p.read_text(encoding="utf-8"))
    out = []
    for c in data["cases"]:
        cwe_num = normalize_cwe_num(c["cwe"])
        out.append({
            "id": c["id"],
            "track": suite_name,
            "tier": c.get("tier", suite_name),
            "language": c["language"],
            "expected_vulnerable": bool(c["expected_vulnerable"]),
            "cwe": cwe_num,
            "cwe_family": infer_family(c.get("cwe_family", ""), cwe_num),
            "match_paths": [c["target_file"]],
            "primary_path": c["target_file"],
            "description": c["description"],
        })
    return out


def load_in_repo_suite(suite_name: str) -> list[dict[str, Any]]:
    manifest_p = ROOT / "corpora" / suite_name / "manifest.json"
    if not manifest_p.exists():
        return []
    data = json.loads(manifest_p.read_text(encoding="utf-8"))
    out = []
    for c in data["cases"]:
        cwe_num = normalize_cwe_num(c["cwe"])
        out.append({
            "id": c["id"],
            "track": suite_name,
            "tier": c.get("tier", suite_name),
            "language": c["language"],
            "expected_vulnerable": bool(c["expected_vulnerable"]),
            "cwe": cwe_num,
            "cwe_family": infer_family(c.get("cwe_family", ""), cwe_num),
            "match_paths": [c["target_file"]] + [f for f in c.get("files", []) if f != c["target_file"]],
            "primary_path": c["target_file"],
            "description": c["description"],
        })
    return out


def load_all_cases(tracks: set[str] | None = None) -> list[dict[str, Any]]:
    loaders = {
        "ironoak_challenge": load_ironoak_challenge,
        "ironoak_polyglot": load_ironoak_polyglot,
        "ironoak_kotlin": lambda: load_in_repo_suite("ironoak_kotlin"),
        "ironoak_swift": lambda: load_in_repo_suite("ironoak_swift"),
        "ironoak_dockerfile": lambda: load_in_repo_suite("ironoak_dockerfile"),
        "ironoak_aws_cdk": lambda: load_in_repo_suite("ironoak_aws_cdk"),
        "castle_c250": load_castle_c250,
        "benchproctor": load_benchproctor,
        "juliet_csharp": load_juliet_csharp,
        "kics_hcl": lambda: load_prepared_suite("kics_hcl"),
        "kics_json": lambda: load_prepared_suite("kics_json"),
        "kics_yaml": lambda: load_prepared_suite("kics_yaml"),
        "kics_dockerfile": lambda: load_prepared_suite("kics_dockerfile"),
        "juliet_php_only": lambda: load_prepared_suite("juliet_php_only"),
        "rustsec_toml": lambda: load_prepared_suite("rustsec_toml"),
        "compiled_asm": lambda: load_prepared_suite("compiled_asm"),
        "dompurify_html": lambda: load_prepared_suite("dompurify_html"),
        "libinjection_sql": lambda: load_prepared_suite("libinjection_sql"),
        "batou_cve": load_batou_cve,
        "batou_bench": load_batou_bench,
        "owasp_python": load_owasp_python,
        "owasp_java": load_owasp_java,
    }
    cases = []
    for name, fn in loaders.items():
        if tracks is None or name in tracks:
            cases.extend(fn())
    return cases


def normalize_sarif_path(uri: str) -> str:
    p = uri.replace("\\", "/")
    if p.startswith("file://"):
        p = p[7:]
    root_str = ROOT.as_posix().rstrip("/") + "/"
    if p.startswith(root_str):
        p = p[len(root_str):]
    if p.startswith("./"):
        p = p[2:]
    idx = p.rfind("corpora/")
    if idx >= 0:
        p = p[idx:]
    elif any(
        p.startswith(prefix)
        for prefix in ("ironoak_challenge/", "ironoak_polyglot/", "ironoak_kotlin/", "ironoak_swift/", "ironoak_dockerfile/", "ironoak_aws_cdk/", "castle_c250/", "batou/", "external/")
    ):
        p = "corpora/" + p
    return p


def extract_cwes_from_obj(obj: Any) -> set[str]:
    found: set[str] = set()
    if isinstance(obj, str):
        for n in CWE_RE.findall(obj):
            found.add(n.lstrip("0") or "0")
    elif isinstance(obj, list):
        for item in obj:
            found.update(extract_cwes_from_obj(item))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("cwe", "cwes", "cwe_ids", "tags", "id", "name", "shortDescription", "fullDescription", "help", "text", "markdown"):
                found.update(extract_cwes_from_obj(v))
    return found


# Official rule-ID -> CWE mappings for specialist engines that omit CWE tags in SARIF output
EXPLICIT_RULE_CWES: dict[str, set[str]] = {
    # Brakeman (Ruby on Rails SAST)
    "BRAKE0000": {"89"},    # SQL Injection
    "BRAKE0002": {"79"},    # Cross-Site Scripting
    "BRAKE0013": {"95"},    # Dangerous Eval / Code Injection
    "BRAKE0014": {"78"},    # Command Injection
    "BRAKE0016": {"22"},    # File Access / Path Traversal
    "BRAKE0018": {"601"},   # Unprotected Redirect
    "BRAKE0025": {"502"},   # Deserialize / Marshal.load
    "BRAKE0120": {"1104"},  # EOL / Unmaintained dependency
    # RuboCop built-in Security/* cops
    "Security/Eval": {"95"},
    "Security/MarshalLoad": {"502"},
    "Security/YAMLLoad": {"502"},
    "Security/Open": {"78", "22"},
    "Security/JSONLoad": {"502"},
    # Hadolint (Dockerfile AST linter)
    "DL3002": {"250"},   # Last user should not be root
    "DL3004": {"250"},   # Do not use sudo
    "DL3020": {"610"},   # Use COPY instead of ADD
    "DL3045": {"610"},   # COPY to relative destination without WORKDIR
    "DL3066": {"250"},   # Non-numeric user-id
    "DL3006": {"1357"},  # Always tag version of image explicitly
    "DL3007": {"1357"},  # Using :latest
    "DL3008": {"1357"},  # Pin versions in apt-get install
    "DL3013": {"1357"},  # Pin versions in pip
    "DL3018": {"1357"},  # Pin versions in apk add
    "DL3041": {"1357"},  # Pin versions in dnf install
    "DL3062": {"1357"},  # Pin versions in go install
    "DL3009": {"459"},   # Delete apt-get lists
    "DL3014": {"758"},   # Use -y switch in apt-get
    "DL3015": {"758"},   # Avoid additional packages (--no-install-recommends)
    "DL3019": {"459"},   # Use --no-cache in apk
    "DL3025": {"758"},   # Use JSON notation for CMD/ENTRYPOINT
    "DL3030": {"758"},   # Use -y in yum
    "DL3032": {"459"},   # yum clean all
    "DL3042": {"459"},   # pip --no-cache-dir
    "DL3059": {"1041"},  # Multiple consecutive RUN instructions
    "DL4006": {"758"},   # Set SHELL -o pipefail before RUN with pipe
    # Checkov Dockerfile checks
    "CKV_DOCKER_1": {"284"},    # Port 22 exposed
    "CKV_DOCKER_2": {"693"},    # Missing HEALTHCHECK
    "CKV_DOCKER_3": {"250"},    # Missing non-root USER
    "CKV_DOCKER_4": {"610"},    # ADD instead of COPY
    "CKV_DOCKER_5": {"665"},    # Update instruction alone
    "CKV_DOCKER_6": {"477"},    # Deprecated MAINTAINER
    "CKV_DOCKER_7": {"1357"},   # Base image :latest tag
    "CKV_DOCKER_8": {"250"},    # Last USER is root
    "CKV_DOCKER_9": {"710"},    # APT instead of apt-get
    "CKV_DOCKER_10": {"706"},   # Relative WORKDIR
    "CKV_DOCKER_11": {"694"},   # Duplicate FROM alias
    "CKV2_DOCKER_1": {"250"},   # sudo used
    "CKV2_DOCKER_2": {"295"},   # curl TLS verification disabled
    "CKV2_DOCKER_3": {"295"},   # wget TLS verification disabled
    "CKV2_DOCKER_4": {"295"},   # pip --trusted-host TLS disabled
    # Trivy Dockerfile checks (DS-*)
    "DS-0001": {"1357"},  # :latest tag used
    "DS-0002": {"250"},   # Image user should not be root
    "DS-0004": {"284"},   # Port 22 exposed
    "DS-0005": {"610"},   # ADD instead of COPY
    "DS-0006": {"694"},   # COPY --from self
    "DS-0007": {"694"},   # Multiple ENTRYPOINT
    "DS-0008": {"682"},   # Exposed port out of range
    "DS-0009": {"706"},   # Relative WORKDIR
    "DS-0010": {"250"},   # RUN using sudo
    "DS-0011": {"706"},   # COPY missing trailing slash
    "DS-0012": {"694"},   # Duplicate FROM aliases
    "DS-0013": {"710"},   # RUN cd
    "DS-0014": {"710"},   # RUN using wget and curl
    "DS-0015": {"459"},   # yum clean all missing
    "DS-0016": {"694"},   # Multiple CMD
    "DS-0017": {"665"},   # package manager update alone
    "DS-0019": {"459"},   # dnf clean all missing
    "DS-0020": {"459"},   # zypper clean missing
    "DS-0021": {"758"},   # apt-get missing -y
    "DS-0022": {"477"},   # Deprecated MAINTAINER
    "DS-0025": {"459"},   # apk add missing --no-cache
    "DS-0026": {"693"},   # No HEALTHCHECK defined
    "DS-0029": {"758"},   # apt-get missing --no-install-recommends
    "DS-0031": {"798"},   # Secrets in ENV/ARG/COPY
}


def parse_sarif(sarif_path: Path) -> dict[str, list[dict[str, Any]]]:
    """Return mapping: normalized_rel_path -> list of {rule_id, cwes, families, line}."""
    doc = json.loads(sarif_path.read_text(encoding="utf-8"))
    by_file: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for run in doc.get("runs", []):
        rule_cwes: dict[str, set[str]] = {}
        rule_descs: dict[str, str] = {}
        driver = run.get("tool", {}).get("driver", {})
        for rule in driver.get("rules", []):
            rid = rule.get("id", "")
            cwes = extract_cwes_from_obj(rule.get("properties", {}))
            cwes |= extract_cwes_from_obj(rule.get("shortDescription", {}))
            cwes |= extract_cwes_from_obj(rule.get("fullDescription", {}))
            cwes |= extract_cwes_from_obj(rule.get("help", {}))
            cwes |= extract_cwes_from_obj(rid)
            for rel in rule.get("relationships", []):
                target = rel.get("target", {})
                tc_name = target.get("toolComponent", {}).get("name", "")
                tid = str(target.get("id", "")).strip()
                if tc_name.upper() == "CWE" and tid.isdigit():
                    cwes.add(tid.lstrip("0") or "0")
                else:
                    cwes |= extract_cwes_from_obj(tid)
            rule_cwes[rid] = cwes
            sd = str(rule.get("shortDescription", {}).get("text", ""))
            rule_descs[rid] = sd

        for res in run.get("results", []):
            rid = res.get("ruleId", "")
            cwes = set(rule_cwes.get(rid, set()))
            cwes |= EXPLICIT_RULE_CWES.get(rid, set())
            cwes |= extract_cwes_from_obj(res.get("properties", {}))
            cwes |= extract_cwes_from_obj(res.get("taxa", []))
            cwes |= extract_cwes_from_obj(res.get("message", {}))

            # Only infer family from ruleId / shortDescription keywords when the tool omitted CWE tags (e.g. Bearer)
            families = set()
            for num in cwes:
                for fam, nums in CWE_FAMILIES.items():
                    if num in nums:
                        families.add(fam)
            if not cwes:
                rid_low = (rid + " " + rule_descs.get(rid, "")).lower().replace("_", "-")
                for kw, fam in [
                    ("sql", "sqli"),
                    ("nosql", "sqli"),
                    ("command-injection", "cmdi"),
                    ("os-command", "cmdi"),
                    ("cmdi", "cmdi"),
                    ("subproc", "cmdi"),
                    ("shell-injection", "cmdi"),
                    ("exec", "cmdi"),
                    ("xss", "xss"),
                    ("cross-site-scripting", "xss"),
                    ("path-traversal", "pathtraver"),
                    ("path-injection", "pathtraver"),
                    ("file-inclusion", "pathtraver"),
                    ("traversal", "pathtraver"),
                    ("ssrf", "ssrf"),
                    ("server-side-request", "ssrf"),
                    ("deserial", "deser"),
                    ("pickle", "deser"),
                    ("yaml", "deser"),
                    ("xxe", "xxe"),
                    ("xml-external", "xxe"),
                    ("ldap", "ldapi"),
                    ("xpath", "xpathi"),
                    ("redirect", "redirect"),
                    ("md5", "hash"),
                    ("sha1", "hash"),
                    ("weak-hash", "hash"),
                    ("cipher", "crypto"),
                    ("crypto", "crypto"),
                    ("random", "weakrand"),
                    ("cookie", "securecookie"),
                    ("eval", "codei"),
                    ("code-injection", "codei"),
                    ("template-injection", "ssti"),
                    ("ssti", "ssti"),
                    ("csrf", "csrf"),
                    ("redos", "redos"),
                    ("regex-dos", "redos"),
                    ("prototype-pollution", "proto"),
                    ("header-injection", "header"),
                    ("crlf", "header"),
                    ("log-injection", "loginjection"),
                    ("trust-boundary", "trustbound"),
                    ("information-leak", "infoleak"),
                    ("sensitive-data-exposure", "infoleak"),
                    ("security-group", "misconfig"),
                    ("iam", "misconfig"),
                    ("0.0.0.0", "misconfig"),
                    ("s3", "misconfig"),
                    ("cors", "misconfig"),
                    ("csp", "misconfig"),
                    ("noopener", "misconfig"),
                    ("sri", "misconfig"),
                    ("integrity", "misconfig"),
                    ("chmod", "misconfig"),
                    ("tls", "crypto"),
                    ("ssl", "crypto"),
                    ("encrypt", "crypto"),
                    ("secret", "secrets"),
                    ("password", "secrets"),
                    ("credential", "secrets"),
                    ("api-key", "secrets"),
                    ("token", "secrets"),
                    ("strcpy", "memory"),
                    ("buffer", "memory"),
                    ("overflow", "memory"),
                    ("format-string", "memory"),
                    ("unsafe", "memory"),
                ]:
                    if kw in rid_low:
                        families.add(fam)

            for loc in res.get("locations", []):
                phys = loc.get("physicalLocation", {})
                uri = phys.get("artifactLocation", {}).get("uri", "")
                if not uri:
                    continue
                norm = normalize_sarif_path(uri)
                line = phys.get("region", {}).get("startLine", 0)
                by_file[norm].append({
                    "rule_id": rid,
                    "cwes": sorted(cwes),
                    "families": sorted(families),
                    "line": line,
                })
    return by_file


def compute_metrics(tp: int, fp: int, tn: int, fn: int) -> dict[str, Any]:
    tpr = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    f1 = (2 * prec * tpr / (prec + tpr)) if (prec + tpr) > 0 else 0.0
    youden = tpr - fpr
    return {
        "cases": tp + fp + tn + fn,
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "tpr": round(tpr, 4),
        "fpr": round(fpr, 4),
        "precision": round(prec, 4),
        "f1": round(f1, 4),
        "youden": round(youden, 4),
    }


def evaluate_sarif(
    cases: list[dict[str, Any]],
    findings_by_file: dict[str, list[dict[str, Any]]],
    tool_name: str,
    elapsed_sec: float | None = None,
) -> dict[str, Any]:
    def score_subset(subset: list[dict[str, Any]], strict: bool) -> dict[str, Any]:
        tp = fp = tn = fn = 0
        for c in subset:
            matched = False
            expected_cwe = c["cwe"]
            expected_fam = c["cwe_family"]
            allowed_cwes = CWE_FAMILIES.get(expected_fam, {expected_cwe}) | {expected_cwe}
            for fpath in c["match_paths"]:
                for fnd in findings_by_file.get(fpath, []):
                    if not strict:
                        matched = True
                        break
                    if expected_fam in fnd["families"] or any(x in allowed_cwes for x in fnd["cwes"]):
                        matched = True
                        break
                if matched:
                    break
            if c["expected_vulnerable"]:
                if matched:
                    tp += 1
                else:
                    fn += 1
            else:
                if matched:
                    fp += 1
                else:
                    tn += 1
        return compute_metrics(tp, fp, tn, fn)

    def score_paired_diff(subset: list[dict[str, Any]]) -> dict[str, Any] | None:
        """Paired-differential scoring for 1:1 (*_tp, *_fp) IaC/fix pairs.

        Isolates findings that fire on the vulnerable fixture and disappear on its paired
        fixed fixture (R(P) \\ R(N)), eliminating background-rule collisions on minimal
        single-rule negative fixtures (e.g., Checkmarx KICS negative controls).
        """
        pairs: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
        for c in subset:
            cid = c["id"]
            if cid.endswith("_tp"):
                pairs[cid[:-3]]["tp"] = c
            elif cid.endswith("_fp"):
                pairs[cid[:-3]]["fp"] = c
        complete = [p for p in pairs.values() if "tp" in p and "fp" in p]
        if not complete:
            return None
        tp = fp = tn = fn = 0
        for p in complete:
            p_rules = {f["rule_id"] for fpth in p["tp"]["match_paths"] for f in findings_by_file.get(fpth, [])}
            n_rules = {f["rule_id"] for fpth in p["fp"]["match_paths"] for f in findings_by_file.get(fpth, [])}
            if p_rules - n_rules:
                tp += 1
            else:
                fn += 1
            if n_rules - p_rules:
                fp += 1
            else:
                tn += 1
        m = compute_metrics(tp, fp, tn, fn)
        m["pairs"] = len(complete)
        return m

    def score_pair(subset: list[dict[str, Any]]) -> dict[str, Any]:
        st = score_subset(subset, strict=True)
        rl = score_subset(subset, strict=False)
        st["any_alert_fpr"] = rl["fpr"]
        st["effective_j"] = round(st["tpr"] - rl["fpr"], 4)
        out: dict[str, Any] = {"strict": st, "relaxed": rl}
        iac_sub = [c for c in subset if c["track"] in PAIRED_IAC_TRACKS]
        if iac_sub and len(iac_sub) >= len(subset) * 0.5:
            pd = score_paired_diff(iac_sub)
            if pd is not None:
                out["paired_diff"] = pd
        return out

    def breakdown(key: str, subset: list[dict[str, Any]] | None = None) -> dict[str, Any]:
        src = cases if subset is None else subset
        groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for c in src:
            groups[c[key]].append(c)
        return {g: score_pair(items) for g, items in sorted(groups.items())}

    indep_cases = [c for c in cases if c["track"] in INDEPENDENT_TRACKS]
    report: dict[str, Any] = {
        "schema_version": 2,
        "tool": tool_name,
        "total_cases": len(cases),
        "independent_cases": len(indep_cases),
        "overall": score_pair(cases),
        "independent_overall": score_pair(indep_cases),
        "by_track": breakdown("track"),
        "by_language": breakdown("language"),
        "independent_by_language": breakdown("language", indep_cases),
        "by_cwe_family": breakdown("cwe_family"),
        "by_tier": breakdown("tier"),
    }
    if elapsed_sec is not None:
        unique_files = sorted({p for c in cases for p in c["match_paths"]})
        total_bytes = sum((ROOT / p).stat().st_size for p in unique_files if (ROOT / p).exists())
        report["performance"] = {
            "elapsed_sec": round(elapsed_sec, 3),
            "files": len(unique_files),
            "bytes": total_bytes,
            "files_per_sec": round(len(unique_files) / max(elapsed_sec, 1e-6), 2),
            "mb_per_sec": round(total_bytes / max(elapsed_sec, 1e-6) / 1_000_000.0, 3),
        }
    return report


def print_summary(cases: list[dict[str, Any]]) -> None:
    print(f"Total indexed cases: {len(cases)}")
    by_track: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_lang: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for c in cases:
        by_track[c["track"]].append(c)
        by_lang[c["language"]].append(c)
    print("\nBy Track:")
    for t, items in sorted(by_track.items()):
        tp = sum(1 for x in items if x["expected_vulnerable"])
        fp = len(items) - tp
        langs = sorted({x["language"] for x in items})
        print(f"  {t:20s} {len(items):5d} cases ({tp:4d} vuln, {fp:4d} safe)  langs={','.join(langs)}")
    print("\nBy Language:")
    for l, items in sorted(by_lang.items()):
        tp = sum(1 for x in items if x["expected_vulnerable"])
        fp = len(items) - tp
        print(f"  {l:12s} {len(items):5d} cases ({tp:4d} vuln, {fp:4d} safe)")


def print_report(rep: dict[str, Any]) -> None:
    o = rep["overall"]["strict"]
    r = rep["overall"]["relaxed"]
    ind = rep.get("independent_overall", {}).get("strict")
    print(f"\n=== SAST Evaluation Scorecard: {rep['tool']} ({rep['total_cases']} cases) ===")
    print(
        f"  Overall (Strict CWE) : TPR={o['tpr']*100:5.1f}%  FPR={o['fpr']*100:5.1f}%  Prec={o['precision']*100:5.1f}%  F1={o['f1']*100:5.1f}%  Youden={o['youden']*100:+6.1f}%  (TP={o['tp']} FP={o['fp']} TN={o['tn']} FN={o['fn']})"
    )
    if ind and ind["cases"] > 0:
        print(
            f"  Independent Only     : TPR={ind['tpr']*100:5.1f}%  FPR={ind['fpr']*100:5.1f}%  Prec={ind['precision']*100:5.1f}%  F1={ind['f1']*100:5.1f}%  Youden={ind['youden']*100:+6.1f}%  (n={ind['cases']}, excl. Batou tracks)"
        )
    print(
        f"  Overall (Relaxed)    : TPR={r['tpr']*100:5.1f}%  FPR={r['fpr']*100:5.1f}%  Prec={r['precision']*100:5.1f}%  F1={r['f1']*100:5.1f}%  Youden={r['youden']*100:+6.1f}%"
    )
    if "performance" in rep:
        p = rep["performance"]
        print(f"  Scan Performance     : {p['elapsed_sec']:.2f}s across {p['files']} files ({p['bytes']/1e6:.2f} MB) -> {p['files_per_sec']:.1f} files/s, {p['mb_per_sec']:.3f} MB/s")
    print("\n  By Track (Strict CWE):")
    for t, vals in rep["by_track"].items():
        s = vals["strict"]
        print(f"    {t:20s} cases={s['cases']:4d} | TPR={s['tpr']*100:5.1f}%  FPR={s['fpr']*100:5.1f}%  F1={s['f1']*100:5.1f}%  Youden={s['youden']*100:+6.1f}%")
    print("\n  By Challenge Tier (Strict CWE):")
    for tier, vals in rep["by_tier"].items():
        s = vals["strict"]
        print(f"    {tier:22s} cases={s['cases']:4d} | TPR={s['tpr']*100:5.1f}%  FPR={s['fpr']*100:5.1f}%  F1={s['f1']*100:5.1f}%  Youden={s['youden']*100:+6.1f}%")


def main() -> None:
    ap = argparse.ArgumentParser(description="Evaluate a SARIF 2.1.0 SAST report against ironoak-sast-bench.")
    ap.add_argument("--summary", action="store_true", help="Print corpus ground-truth summary and exit")
    ap.add_argument("--export-ground-truth", type=Path, help="Write unified ground-truth JSON manifest")
    ap.add_argument("--sarif", type=Path, help="Path to SARIF 2.1.0 output file")
    ap.add_argument("--tool", default="unknown", help="Tool name for report")
    ap.add_argument("--tracks", help="Comma-separated tracks to evaluate (default: all available)")
    ap.add_argument("--langs", help="Comma-separated languages to evaluate (default: all)")
    ap.add_argument("--elapsed", type=float, help="Wall-clock scan time in seconds")
    ap.add_argument("--out", type=Path, help="Write evaluation scorecard JSON")
    args = ap.parse_args()

    tracks = set(args.tracks.split(",")) if args.tracks else None
    cases = load_all_cases(tracks)
    if args.langs:
        allowed_langs = {x.strip().lower() for x in args.langs.split(",") if x.strip()}
        cases = [c for c in cases if c["language"] in allowed_langs]

    if args.export_ground_truth:
        args.export_ground_truth.parent.mkdir(parents=True, exist_ok=True)
        args.export_ground_truth.write_text(json.dumps({"schema_version": 1, "cases": cases}, indent=2) + "\n")
        print(f"Exported {len(cases)} ground-truth cases to {args.export_ground_truth}")

    if args.summary or not args.sarif:
        print_summary(cases)
        return

    findings = parse_sarif(args.sarif)
    rep = evaluate_sarif(cases, findings, args.tool, args.elapsed)
    print_report(rep)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(rep, indent=2) + "\n")
        print(f"\nWrote scorecard to {args.out}")


if __name__ == "__main__":
    main()
