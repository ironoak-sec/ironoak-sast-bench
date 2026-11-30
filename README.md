# Ironoak SAST Benchmark Suite (`ironoak-sast-bench`)

> **A reproducible, anti-cheat–verified, SARIF 2.1.0–native polyglot SAST benchmark spanning ALL 18 Ironoak languages — 30,962 zero-clone TP/FP cases (29,872 strictly independent) unifying BenchProctor (21 real-world frameworks), Checkmarx KICS (Terraform HCL & CloudFormation/OpenAPI/ARM/K8s JSON), OWASP BenchmarkJava & BenchmarkPython, split NIST Juliet C# & SARD tagless PHP, RustSec Advisory DB, DOMPurify & libinjection (XSS + SQLi), real `clang -S` x86_64 GAS assembly, peer-reviewed CASTLE-C250, Batou's suites, and 100%-unique polyglot & cross-file challenges as the scientific foundation for [Ironoak SAST](https://github.com/ironoak-sec).**

---

## Why This Benchmark Exists

Most SAST evaluations either test toy single-file patterns (hiding cross-file and sanitizer failures), pad small languages with rename-only template clones, or score tools on their own regression tests. `ironoak-sast-bench` eliminates all three with an automated anti-cheat gate ([`scripts/audit_benchmark.py`](scripts/audit_benchmark.py)):

- **Zero rename-clone padding across ALL 18 Ironoak languages:** Every single one of Ironoak's 18 supported language modes carries **458 to 4,200 real upstream security cases** (`java` 4,200, `python` 3,428, `hcl` 2,280, `cpp` 2,212, `json` 1,878, `javascript` 1,638, `php` 1,618, `c` 1,492, `csharp` 1,468, `typescript` 1,462, `php_only` 1,424, `toml` 1,420, `go` 1,410, `rust` 1,346, `html` 1,238, `asm` 1,170, `sql` 820, `bash` 458) — zero artificial template clones.
- **Real-world frameworks, IaC, advisories & compiled assembly:** Unifies **BenchProctor `2026.11.22.1`** (21 framework targets), **Checkmarx KICS** (763 Terraform HCL queries + 519 JSON CloudFormation/OpenAPI/Azure ARM/K8s queries), **OWASP Benchmark**, split **NIST Juliet C#** & **NIST SARD tagless PHP**, **RustSec Advisory DB**, **DOMPurify**, **`libinjection`**, **`clang -S`** x86_64 GAS compiled from real C vulnerabilities, and **CASTLE-C250**.
- **Explicit in-sample isolation (`independent_overall`):** [`scripts/evaluate.py`](scripts/evaluate.py) always computes a **Strictly Independent** aggregate (`n = 29,872`, excluding Batou's own `batou_bench` & `batou_cve` tracks).
- **Zero-dependency SARIF 2.1.0 evaluator:** Strict CWE-Aware and Relaxed TPR, FPR, Precision, F1, Youden's Index (`J = TPR - FPR`), and scan throughput.

![Corpus Coverage Overview](charts/corpus_overview.svg)

---

## Benchmark Tracks (16 Tracks · 30,962 Cases · All 18 Ironoak Languages)

| Track | Independence | Source & License | Cases (Vuln / Safe) | Languages & Scope |
| :--- | :---: | :--- | :---: | :--- |
| **`benchproctor`** | **Independent** | [`TheAuditorTool/BenchProctor`](https://github.com/TheAuditorTool/BenchProctor) `@0887c7d1` (Apache-2.0, fetched) | **14,012** (7,006 / 7,006) | 10 langs · 21 framework targets: Spring Boot, Jakarta EE, Django, FastAPI, Flask, Express, Koa, NestJS, Gin, `net/http`, Axum, Actix-web, Laravel, Symfony, C++ `httplib`, C, Bash |
| **`owasp_java`** | **Independent** | [`OWASP-Benchmark/BenchmarkJava`](https://github.com/OWASP-Benchmark/BenchmarkJava) `@10dfcc54` (GPL-2.0, fetched) | **2,740** (1,415 / 1,325) | Java (`expectedresults-1.2.csv`, 11 CWE categories) |
| **`kics_hcl`** | **Independent** | [`Checkmarx/kics`](https://github.com/Checkmarx/kics) `@39fc33be` (Apache-2.0, fetched) | **2,254** (1,127 / 1,127) | Terraform HCL across 763 real AWS/Azure/GCP/Alicloud/K8s/GitHub security queries |
| **`kics_json`** | **Independent** | [`Checkmarx/kics`](https://github.com/Checkmarx/kics) `@39fc33be` (Apache-2.0, fetched) | **1,858** (929 / 929) | Valid JSON across 519 real CloudFormation, OpenAPI, Azure ARM, K8s & Terraform JSON queries |
| **`juliet_php_only`** | **Independent** | [`NIST SARD / Stivalet PHP`](https://github.com/snyk-schmidtty/juliet-php) `@6c8ea181` (Public Domain, fetched) | **1,400** (700 / 700) | Tagless `php_only` (cleanly stripped `<?php`/`?>`) across 8 CWEs (SQLi, XSS, CMDi, LDAPi, XMLi, Codei, Include, Access Control) |
| **`rustsec_toml`** | **Independent** | [`rustsec/advisory-db`](https://github.com/rustsec/advisory-db) `@05e4504a` (CC0-1.0, fetched) | **1,400** (700 / 700) | Paired vulnerable vs. patched `Cargo.toml` manifests from 700 real RustSec CVEs (`CWE-1104`) |
| **`juliet_csharp`** | **Independent** | [`NIST Juliet C#`](https://github.com/snyk-schmidtty/juliet-test-suite-csharp) `@adf33141` split via [`scripts/prepare_juliet_csharp.py`](scripts/prepare_juliet_csharp.py) (Public Domain) | **1,326** (663 / 663) | C# across 17 security CWEs (cleanly split into pure `*_bad.cs` TP and `*_good.cs` TN files) |
| **`owasp_python`** | **Independent** | [`OWASP-Benchmark/BenchmarkPython`](https://github.com/OWASP-Benchmark/BenchmarkPython) `@f1291485` (GPL-3.0, fetched) | **1,230** (452 / 778) | Python (`expectedresults-0.1.csv`) |
| **`dompurify_html`** | **Independent** | [`cure53/DOMPurify`](https://github.com/cure53/DOMPurify) `@f8bd12e1` (Apache-2.0) + [`client9/libinjection`](https://github.com/client9/libinjection) `@e86ff401` (BSD-3) | **1,218** (609 / 609) | Real browser XSS & mXSS payloads vs. DOMPurify-sanitized / HTML-escaped controls (`CWE-79`) |
| **`compiled_asm`** | **Independent** | Real `clang -S -O0` x86_64 GAS compiled from `CASTLE-C250` + `BenchProctor C` | **1,146** (605 / 541) | Real compiler-emitted `.S` assembly programs preserving ground-truth C memory/injection CWEs (100% Ironoak `asm` parse-verified) |
| **`libinjection_sql`** | **Independent** | [`client9/libinjection`](https://github.com/client9/libinjection) `@e86ff401` (BSD-3-Clause, fetched) | **800** (400 / 400) | Real-world captured SQLi payloads vs. `false_positives.txt` properly escaped queries (`CWE-89`, 100% Ironoak `sql` parse-verified) |
| **`castle_c250`** | **Independent** | [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) `@c7391c9e` (MIT, vendored) | **250** (150 / 100) | Peer-reviewed academic C benchmark across 25 CWEs (memory safety, UAF, OOB, format strings, injection, secrets) |
| **`ironoak_polyglot`** | **Independent** | [`scripts/build_polyglot_corpus.py`](scripts/build_polyglot_corpus.py) (MIT, in-repo) | **196** (98 / 98) | **100% structurally unique, zero-clone** coverage across 10 languages (AWS/GCP/Azure/K8s HCL, `php_only`, ASM, SQL, HTML, JSON, TOML, Bash, Express TS, Go) |
| **`ironoak_challenge`** | **Independent** | Original hand-crafted hard suite (MIT, in-repo) | **42** (21 / 21) | 10 langs: 3-file cross-module wrappers, secondary-parse unknown wrappers, bitmask sanitizer traps, CFG allowlist guards |
| **`batou_bench`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **996** (498 / 498) | C, C++, C#, Go, JS, PHP, Rust (excluded from `independent_overall`) |
| **`batou_cve`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **94** (47 / 47) | Go, Java, JS, PHP, Python paired CVEs (excluded from `independent_overall`) |

> **Fast clone & clean licensing:** Git tracks only the **1,578 MIT-licensed in-repo cases** (`ironoak_polyglot`, `castle_c250`, `ironoak_challenge`, `batou_bench`, `batou_cve`). All 11 large upstream suites (**29,384 cases**) materialize cleanly at pinned commits into gitignored `corpora/external/` via `scripts/fetch_corpora.py --all-external`, `scripts/prepare_juliet_csharp.py`, and `scripts/prepare_upstream_suites.py`.

---

## Automated Anti-Cheat & Fairness Verification (`scripts/audit_benchmark.py`)

Every baseline run and corpus change must pass [`scripts/audit_benchmark.py`](scripts/audit_benchmark.py) with **0 violations**:

1. **Structural Uniqueness Gate (`>= 95%`):** Rejects rename-clone padding in authored MIT suites (`ironoak_polyglot` & `ironoak_challenge`). Every large track comes strictly from pinned upstream open-source security corpora.
2. **Zero Unmapped CWEs Gate:** Verifies every one of the 30,962 cases across all 16 tracks (including all 102 Checkmarx KICS CWEs, RustSec `CWE-1104`, NIST SARD `CWE-91`, CASTLE `CWE-126`/`CWE-457`, and `CWE-117`) maps cleanly to a canonical family in `evaluate.CWE_FAMILIES`.
3. **In-Sample Isolation Gate:** Enforces that `batou_bench` and `batou_cve` are strictly excluded from `independent_overall` (`n = 29,872`).
4. **Zero Silent Framework Drops Gate:**
   - **CodeQL Java (per-Maven project):** Running CodeQL on the parent folder of 6 sibling Maven projects silently skipped 5 of 6 BenchProctor Java sub-projects (`+3.8%`). Running CodeQL separately on each of the 6 Maven sub-projects (`jakarta`, `jakarta-legacy`, `jakarta-lts`, `spring`, `spring-legacy`, `spring-lts`) lifted CodeQL Java on BenchProctor 5× to **`+18.8%`** (`+41.9%` overall across 4,180 Java cases).
   - **Semgrep `--no-git-ignore`:** Prevents Semgrep from silently skipping gitignored `corpora/external/` suites (explicitly verified on `juliet_csharp`, `kics_hcl`, and `kics_json`).
   - **Batou Neutral Staging:** Stages every external suite outside `external/` and `testcode/` paths so Batou's built-in vendor-dir filter never drops findings (verified across all 10/10 BenchProctor languages).
   - **Gosec Full Go Compilation:** All 4 BenchProctor Go modules and `ironoak_polyglot/go` compile cleanly (`go vet ./...`) with findings in 4/4 modules.
5. **SARIF URI Match Gate (`>= 98%`):** Confirms >99.5% of finding files across all raw SARIF reports map cleanly to ground-truth paths.
6. **Ironoak Parse Verification:** `kics_json` (100.0%, 1,858/1,858), `rustsec_toml` (100.0%, 1,400/1,400), `compiled_asm` (100.0%, 1,146/1,146), `libinjection_sql` (100.0%, 800/800), `juliet_php_only` (99.6%, 1,394/1,400), `kics_hcl` (98.1%, 2,212/2,254), `juliet_csharp` (100.0%, 1,326/1,326), `castle_c250` (100.0%, 250/250), `ironoak_polyglot` (100.0%, 196/196), and `dompurify_html` (80.2% clean parse, ~19.8% intentionally malformed browser mXSS payloads exercising error recovery).

---

## Multi-Tool Empirical Leaderboard (30,962 Cases · 5 Tools · 9 Configs)

![Strictly Independent Multi-Tool SAST Accuracy Quadrant](charts/owasp_roc_quadrant.svg)

### Strictly Independent Scorecard (Strict CWE-Aware Scoring)

| Tool & Configuration | Independent Scope | Scan Time | Throughput | Indep. TPR | Indep. FPR | Indep. F1 | **Indep. Youden (J)** | All-Track J (`n`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **CodeQL `2.27.6` (Java, per-Maven)** | Java (`n = 4,180`) | 534.1 s | 7.8 f/s | 66.5% | 24.6% | 70.0% | **+41.9%** | +41.9% (4,180) |
| **Bandit `1.9.4`** | Python (`n = 3,398`) | **4.2 s** | **825.2 f/s** | 34.2% | 8.5% | 47.4% | **+25.8%** | +25.8% (3,428) |
| **Batou `080cfa8e` (`--with-regex`)** | All 18L (`n = 29,872`) | 22.0 s | 1,411.2 f/s | 36.8% | 15.7% | 48.3% | **+21.2%** | +23.5% (30,962) |
| **Gosec `2.30.0`** | Go (`n = 1,220`) | 6.5 s | 219.1 f/s | 27.4% | 9.3% | 40.1% | **+18.0%** | +21.4% (1,410) |
| **Batou `080cfa8e` (default dataflow)** | All 18L (`n = 29,872`) | 21.8 s | **1,420.7 f/s** | 20.5% | 8.4% | 31.8% | **+12.1%** | +14.3% (30,962) |
| **Semgrep OSS `1.165.0` (`p/default`)** | All 18L (`n = 29,872`) | 128.1 s | 242.0 f/s | 16.3% | 7.8% | 26.3% | **+8.5%** | +8.8% (30,962) |
| **CodeQL `2.27.6` (JS/TS `security-extended`)** | JS/TS (`n = 2,902`) | 55.9 s | 55.5 f/s | 14.1% | **5.7%** | 23.6% | **+8.5%** | +9.0% (3,100) |
| **Semgrep OSS `1.165.0` (`sec-audit+owasp+cwe25`)** | All 18L (`n = 29,872`) | 101.6 s | 304.9 f/s | 14.5% | 6.4% | 24.0% | **+8.1%** | +8.3% (30,962) |
| **CodeQL `2.27.6` (Python `security-extended`)** | Python (`n = 3,398`) | 40.9 s | 84.0 f/s | 15.0% | 7.9% | 24.1% | **+7.1%** | +7.4% (3,428) |

---

## Generalization Collapse Across Strictly Independent Tracks

![Generalization Collapse Across 8 Strictly Independent Upstream Tracks](charts/semgrep_challenge_gaps.svg)

| Track (Cases) | Semgrep `p/default` | Semgrep `sec-audit` | Batou default | Batou `--with-regex` | CodeQL 2.27 | Bandit / Gosec |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`owasp_java`** (2,740 Java) | +46.5% | +47.9% | +55.5% | **+85.7%** | +53.3% | — |
| **`owasp_python`** (1,230 Py) | +14.2% | +18.3% | +34.5% | **+87.9%** | +2.6% | +36.9% (Bandit) |
| **`benchproctor`** (14,012 · 10L · 21 FWs) | **+6.0%** | **+5.9%** | **+11.8%** | **+20.5%** | +11.1%\* *(Java +18.8%, Py +9.8%, JS/TS +8.2%)* | +19.6% Py / +17.3% Go |
| **`kics_hcl`** (2,254 Terraform HCL) | **+7.4%** | +1.5% | 0.0% | 0.0% | — | — |
| **`kics_json`** (1,858 CFN/OpenAPI/ARM/K8s) | **+1.0%** | +0.7% | 0.0% | 0.0% | — | — |
| **`juliet_php_only`** (1,400 tagless PHP) | 0.0% | 0.0% | 0.0% | **-6.1%** *(22.7% / 28.9%)* | — | — |
| **`rustsec_toml`** (1,400 RustSec Cargo.toml) | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`juliet_csharp`** (1,326 C# · 17 CWEs) | **0.0%** *(4.1% / 4.1%)* | **0.0%** *(4.8% / 4.8%)* | +3.6% | **+16.1%** | — | — |
| **`dompurify_html`** (1,218 DOMPurify XSS) | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`compiled_asm`** (1,146 `clang -S` GAS) | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`libinjection_sql`** (800 real SQLi) | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`castle_c250`** (250 C · 25 CWEs) | **0.0%** | **-4.3%** | +3.7% | **+6.0%** | — | — |
| **`ironoak_polyglot`** (196 unique · 10L) | +13.3% | +10.2% | +8.2% | **+14.3%** | +50.0%\* *(TS, **0% FPR**)* | +83.3%\* (Gosec, Go) |
| **`ironoak_challenge`** (42 hard) | +33.3% | +19.1% | +33.3% | **+52.4%** | +50.0% Py / +33.3% JS-TS | +50.0% Py / +25.0% Go |

---

## 18-Language Coverage & Blind-Spot Matrix (30,962 Zero-Clone Cases)

![18-Language Coverage and Blind-Spot Matrix](charts/language_blindspot_matrix.svg)

| Language | Total Cases | Semgrep `p/default` (J) | Semgrep `sec-audit` (J) | Batou default (J) | Batou `--with-regex` (J) | CodeQL 2.27 (J) | Bandit / Gosec (J) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`asm`** | 1,170 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`bash`** | 458 | 0.0% | 0.0% | +0.9% | +1.3% | — | — |
| **`c`** | 1,492 | 0.0% | +0.7% | +10.0% | +14.6% | — | — |
| **`cpp`** | 2,212 | 0.0% | 0.0% | +7.3% | +8.8% | — | — |
| **`csharp`** | 1,468 | +2.2% | +1.8% | +11.6% | +23.8% | — | — |
| **`go`** | 1,410 | +24.1% | +23.0% | +40.3% | +45.5% | — | +21.4% |
| **`hcl`** | 2,280 | +7.8% | +1.8% | 0.0% | 0.0% | — | — |
| **`html`** | 1,238 | +0.2% | 0.0% | 0.0% | 0.0% | — | — |
| **`java`** | 4,200 | +33.8% | +34.8% | +41.4% | +64.3% | +41.9% | — |
| **`javascript`** | 1,638 | +6.2% | +5.9% | +17.1% | +35.6% | +9.2% | — |
| **`json`** | 1,878 | +1.0% | +0.6% | 0.0% | 0.0% | — | — |
| **`php`** | 1,618 | +5.7% | +2.8% | +20.2% | +28.4% | — | — |
| **`php_only`** | 1,424 | 0.0% | 0.0% | 0.0% | -5.6% | — | — |
| **`python`** | 3,428 | +13.9% | +15.6% | +24.4% | +48.4% | +7.4% | +25.8% |
| **`rust`** | 1,346 | 0.0% | 0.0% | +15.2% | +24.7% | — | — |
| **`sql`** | 820 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`toml`** | 1,420 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`typescript`** | 1,462 | +5.5% | +4.8% | +3.7% | +25.7% | +8.8% | — |

---

## Reproducing & Running the Anti-Cheat Audit

```bash
git clone https://github.com/ironoak-sec/ironoak-sast-bench.git
cd ironoak-sast-bench

# 1. Fetch all pinned external corpora (BenchProctor 14K + KICS + OWASP + Juliet + RustSec + DOMPurify + libinjection)
python3 scripts/fetch_corpora.py --all-external

# 2. Materialize split NIST Juliet C# (1,326 cases) & the 7 real upstream suites (10,076 cases)
python3 scripts/prepare_juliet_csharp.py
python3 scripts/prepare_upstream_suites.py

# 3. Verify all 30,962 cases across 16 tracks / 18 languages & run the automated anti-cheat audit
python3 scripts/evaluate.py --summary
python3 scripts/audit_benchmark.py

# 4. Evaluate ANY SARIF 2.1.0 SAST tool
python3 scripts/evaluate.py \
  --sarif path/to/tool-output.sarif \
  --tool "MySAST v1.0" \
  --elapsed 4.20 \
  --out results/my_sast.json

# 5. Re-run Semgrep OSS (--no-git-ignore) & regenerate all 4 SVG charts
python3 scripts/run_semgrep.py
python3 scripts/generate_charts.py
```

---

## Upstream Attribution & Licenses

- **Ironoak Polyglot, Challenge Suites, audit & SARIF evaluator:** MIT License ([`LICENSE`](LICENSE)).
- **BenchProctor `2026.11.22.1` (fetched externally):** Apache-2.0 License, [`TheAuditorTool/BenchProctor`](https://github.com/TheAuditorTool/BenchProctor) commit `0887c7d1`.
- **Checkmarx KICS (fetched externally):** Apache-2.0 License, [`Checkmarx/kics`](https://github.com/Checkmarx/kics) commit `39fc33be`.
- **RustSec Advisory DB (fetched externally):** CC0-1.0 Public Domain, [`rustsec/advisory-db`](https://github.com/rustsec/advisory-db) commit `05e4504a`.
- **DOMPurify (fetched externally):** Apache-2.0 / MPL-2.0, [`cure53/DOMPurify`](https://github.com/cure53/DOMPurify) commit `f8bd12e1`.
- **libinjection (fetched externally):** BSD-3-Clause, [`client9/libinjection`](https://github.com/client9/libinjection) commit `e86ff401`.
- **CASTLE-C250 (`corpora/castle_c250/`):** MIT License, [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) commit `c7391c9e` ([`corpora/castle_c250/LICENSE.castle`](corpora/castle_c250/LICENSE.castle)).
- **Batou Testdata (`corpora/batou/`):** MIT License, [`turenlabs/batou`](https://github.com/turenlabs/batou) commit `080cfa8e` ([`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou)).
- **OWASP BenchmarkJava / BenchmarkPython (fetched externally):** GPL-2.0 / GPL-3.0, [`OWASP-Benchmark`](https://github.com/OWASP-Benchmark).
- **NIST Juliet C# & SARD PHP Test Suites (fetched externally):** Public Domain (NIST / NSA CAS), pinned in [`corpora/sources.json`](corpora/sources.json).
