# Ironoak SAST Benchmark Suite (`ironoak-sast-bench`)

> **A reproducible, anti-cheat–verified, SARIF 2.1.0–native polyglot SAST benchmark spanning ALL 18 Ironoak languages — 20,886 zero-padding TP/FP cases (19,796 strictly independent) unifying BenchProctor (21 real-world frameworks), OWASP BenchmarkJava & BenchmarkPython, split NIST Juliet C#, peer-reviewed CASTLE-C250, Batou's suites, and 100%-unique polyglot & cross-file challenges as the scientific foundation for [Ironoak SAST](https://github.com/ironoak-sec).**

---

## Why This Benchmark Exists

Most SAST evaluations either test toy single-file patterns (hiding cross-file and sanitizer failures), pad small languages with rename-only template clones, or score tools on their own regression tests. `ironoak-sast-bench` eliminates all three with an automated anti-cheat gate ([`scripts/audit_benchmark.py`](scripts/audit_benchmark.py)):

- **Zero rename-clone padding:** 10 major programming languages draw **1,346 to 4,200 real upstream cases each** (`java` 4,200, `python` 3,428, `cpp` 2,212, `javascript` 1,638, `php` 1,618, `c` 1,492, `csharp` 1,468, `typescript` 1,462, `go` 1,410, `rust` 1,346), `bash` has **458 real cases**, and the 7 remaining config/markup/query/ASM/tagless-PHP modes (`hcl`, `php_only`, `asm`, `html`, `json`, `sql`, `toml`) are **100% structurally unique** (20–26 distinct cases each, zero artificial inflation).
- **Real-world frameworks & API generations:** Integrates **BenchProctor `2026.11.22.1`** (Apache-2.0) across 21 framework targets (Spring Boot 2.7/3.5/4.1, Jakarta EE, Django, FastAPI, Flask, Express, Koa, NestJS, Gin, `net/http`, Axum, Actix-web, Laravel, Symfony, C++ `httplib`, C, Bash), **OWASP Benchmark**, split **NIST Juliet C#**, and **CASTLE-C250**.
- **Explicit in-sample isolation (`independent_overall`):** [`scripts/evaluate.py`](scripts/evaluate.py) always computes a **Strictly Independent** aggregate (`n = 19,796`, excluding Batou's own `batou_bench` & `batou_cve` tracks).
- **Zero-dependency SARIF 2.1.0 evaluator:** Strict CWE-Aware and Relaxed TPR, FPR, Precision, F1, Youden's Index (`J = TPR - FPR`), and scan throughput.

![Corpus Coverage Overview](charts/corpus_overview.svg)

---

## Benchmark Tracks (9 Tracks · 20,886 Cases · All 18 Ironoak Languages)

| Track | Independence | Source & License | Cases (Vuln / Safe) | Languages & Frameworks |
| :--- | :---: | :--- | :---: | :--- |
| **`benchproctor`** | **Independent** | [`TheAuditorTool/BenchProctor`](https://github.com/TheAuditorTool/BenchProctor) `@0887c7d1` (Apache-2.0, fetched) | **14,012** (7,006 / 7,006) | 10 langs · 21 framework targets: Spring Boot, Jakarta EE, Django, FastAPI, Flask, Express, Koa, NestJS, Gin, `net/http`, Axum, Actix-web, Laravel, Symfony, C++ `httplib`, C, Bash |
| **`owasp_java`** | **Independent** | [`OWASP-Benchmark/BenchmarkJava`](https://github.com/OWASP-Benchmark/BenchmarkJava) `@10dfcc54` (GPL-2.0, fetched) | **2,740** (1,415 / 1,325) | Java (`expectedresults-1.2.csv`, 11 CWE categories) |
| **`juliet_csharp`** | **Independent** | [`NIST Juliet C#`](https://github.com/snyk-schmidtty/juliet-test-suite-csharp) `@adf33141` split via [`scripts/prepare_juliet_csharp.py`](scripts/prepare_juliet_csharp.py) (Public Domain) | **1,326** (663 / 663) | C# across 17 security CWEs (cleanly split into pure `*_bad.cs` TP and `*_good.cs` TN files) |
| **`owasp_python`** | **Independent** | [`OWASP-Benchmark/BenchmarkPython`](https://github.com/OWASP-Benchmark/BenchmarkPython) `@f1291485` (GPL-3.0, fetched) | **1,230** (452 / 778) | Python (`expectedresults-0.1.csv`) |
| **`castle_c250`** | **Independent** | [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) `@c7391c9e` (MIT, vendored) | **250** (150 / 100) | Peer-reviewed academic C benchmark across 25 CWEs (memory safety, UAF, OOB, format strings, injection, secrets) |
| **`ironoak_polyglot`** | **Independent** | [`scripts/build_polyglot_corpus.py`](scripts/build_polyglot_corpus.py) (MIT, in-repo) | **196** (98 / 98) | **100% structurally unique, zero-clone** coverage for real AWS/GCP/Azure/K8s HCL, tagless `php_only`, x86_64/AArch64 ASM, SQL, HTML, JSON, TOML, Bash, Express TS, Go |
| **`ironoak_challenge`** | **Independent** | Original hand-crafted hard suite (MIT, in-repo) | **42** (21 / 21) | 10 langs: 3-file cross-module wrappers, secondary-parse unknown wrappers, bitmask sanitizer traps, CFG allowlist guards |
| **`batou_bench`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **996** (498 / 498) | C, C++, C#, Go, JS, PHP, Rust (excluded from `independent_overall`) |
| **`batou_cve`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **94** (47 / 47) | Go, Java, JS, PHP, Python paired CVEs (excluded from `independent_overall`) |

> **Fast clone & clean licensing:** Git tracks only the **1,578 MIT-licensed in-repo cases** (`ironoak_polyglot`, `castle_c250`, `ironoak_challenge`, `batou_bench`, `batou_cve`). All large upstream suites (`benchproctor`, `owasp_java`, `owasp_python`, `juliet_csharp`) materialize cleanly at pinned commits into gitignored `corpora/external/` via `scripts/fetch_corpora.py`.

---

## Automated Anti-Cheat & Fairness Verification (`scripts/audit_benchmark.py`)

Every baseline run and corpus change must pass [`scripts/audit_benchmark.py`](scripts/audit_benchmark.py) with **0 violations**:

1. **Structural Uniqueness Gate (`>= 95%`):** Rejects rename-clone padding in authored MIT suites (`ironoak_polyglot` & `ironoak_challenge`). Every HCL case uses real provider-specific resources (`aws_*`, `google_*`, `azurerm_*`, `kubernetes_*`) rather than renamed clones.
2. **Zero Unmapped CWEs Gate:** Verifies every one of the 20,886 cases maps to a canonical family in `evaluate.CWE_FAMILIES` (including `CWE-126`, `CWE-457`, and `CWE-117`).
3. **In-Sample Isolation Gate:** Enforces that `batou_bench` and `batou_cve` are strictly excluded from `independent_overall` (`n = 19,796`).
4. **Zero Silent Framework Drops Gate:**
   - **CodeQL Java (per-Maven project):** Running CodeQL on the parent folder of 6 sibling Maven projects silently skipped 5 of 6 BenchProctor Java sub-projects (`+3.8%`). Running CodeQL separately on each of the 6 Maven sub-projects (`jakarta`, `jakarta-legacy`, `jakarta-lts`, `spring`, `spring-legacy`, `spring-lts`) lifted CodeQL Java on BenchProctor 5× to **`+18.8%`** (`+41.9%` overall across 4,180 Java cases).
   - **Semgrep `--no-git-ignore`:** Prevents Semgrep from silently skipping gitignored `corpora/external/juliet-csharp-split/`.
   - **Batou Neutral Staging:** Stages every external suite outside `external/` and `testcode/` paths so Batou's built-in vendor-dir filter never drops findings (verified findings across all 10/10 BenchProctor languages).
   - **Gosec Full Go Compilation:** All 4 BenchProctor Go modules and `ironoak_polyglot/go` compile cleanly (`go vet ./...`) with findings in 4/4 modules.
5. **SARIF URI Match Gate (`>= 98%`):** Confirms >99.5% of finding files across all raw SARIF reports map cleanly to ground-truth paths.
6. **Zero-Error Parse Verification:** All 1,326 split `juliet_csharp` files, 250 `castle_c250` files, 196 `ironoak_polyglot` files (incl. 24 tagless `php_only` files), 67 `ironoak_challenge` files, and 2,791 `owasp_java` files parse with **0 syntax errors** in Ironoak's assembly parser.

---

## Multi-Tool Empirical Leaderboard (20,886 Cases · 5 Tools · 9 Configs)

![Strictly Independent Multi-Tool SAST Accuracy Quadrant](charts/owasp_roc_quadrant.svg)

### Strictly Independent Scorecard (Strict CWE-Aware Scoring)

| Tool & Configuration | Independent Scope | Scan Time | Throughput | Indep. TPR | Indep. FPR | Indep. F1 | **Indep. Youden (J)** | All-Track J (`n`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **CodeQL `2.27.6` (Java, per-Maven)** | Java (`n = 4,180`) | 534.1 s | 7.8 f/s | 66.5% | 24.6% | 70.0% | **+41.9%** | +41.9% (4,180) |
| **Batou `080cfa8e` (`--with-regex`)** | All 18L (`n = 19,796`) | 42.6 s | 490.4 f/s | 54.0% | 21.3% | 61.5% | **+32.7%** | +35.6% (20,886) |
| **Bandit `1.9.4`** | Python (`n = 3,398`) | **4.2 s** | **825.2 f/s** | 34.2% | 8.5% | 47.4% | **+25.8%** | +25.8% (3,428) |
| **Batou `080cfa8e` (default dataflow)** | All 18L (`n = 19,796`) | 32.4 s | 645.7 f/s | 30.8% | 12.3% | 42.9% | **+18.4%** | +21.3% (20,886) |
| **Gosec `2.30.0`** | Go (`n = 1,220`) | 6.5 s | 219.1 f/s | 27.4% | 9.3% | 40.1% | **+18.0%** | +21.4% (1,410) |
| **Semgrep OSS `1.165.0` (`sec-audit+owasp+cwe25`)** | All 18L (`n = 19,796`) | 176.1 s | 118.8 f/s | 21.5% | 9.3% | 32.8% | **+12.2%** | +12.3% (20,886) |
| **Semgrep OSS `1.165.0` (`p/default`)** | All 18L (`n = 19,796`) | 154.1 s | 135.7 f/s | 23.3% | 11.2% | 34.6% | **+12.1%** | +12.3% (20,886) |
| **CodeQL `2.27.6` (JS/TS `security-extended`)** | JS/TS (`n = 2,902`) | 55.9 s | 55.5 f/s | 14.1% | **5.7%** | 23.6% | **+8.5%** | +9.0% (3,100) |
| **CodeQL `2.27.6` (Python `security-extended`)** | Python (`n = 3,398`) | 40.9 s | 84.0 f/s | 15.0% | 7.9% | 24.1% | **+7.1%** | +7.4% (3,428) |

---

## Generalization Collapse Across Strictly Independent Tracks

![Generalization Collapse Across 6 Strictly Independent Benchmark Tracks](charts/semgrep_challenge_gaps.svg)

| Track (Cases) | Semgrep `p/default` | Semgrep `sec-audit` | Batou default | Batou `--with-regex` | CodeQL 2.27 | Bandit / Gosec |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`owasp_java`** (2,740 Java) | +46.5% | +47.9% | +55.5% | **+85.7%** | +53.3% | — |
| **`owasp_python`** (1,230 Py) | +14.2% | +18.3% | +34.5% | **+87.9%** | +2.6% | +36.9% (Bandit) |
| **`benchproctor`** (14,012 · 10L · 21 FWs) | **+6.0%** | **+5.9%** | **+11.8%** | **+20.5%** | +11.1%\* *(Java +18.8%, Py +9.8%, JS/TS +8.2%)* | +19.6% Py / +17.3% Go |
| **`juliet_csharp`** (1,326 C# · 17 CWEs) | **0.0%** *(4.1% / 4.1%)* | **0.0%** *(4.8% / 4.8%)* | +3.0% | **+15.5%** | — | — |
| **`castle_c250`** (250 C · 25 CWEs) | **0.0%** | **-4.3%** | +3.7% | **+6.0%** | — | — |
| **`ironoak_polyglot`** (196 unique · 10L) | +13.3% | +10.2% | +8.2% | **+14.3%** | +50.0%\* *(TS, **0% FPR**)* | +83.3%\* (Gosec, Go) |
| **`ironoak_challenge`** (42 hard) | +33.3% | +19.1% | +33.3% | **+52.4%** | +50.0% Py / +33.3% JS-TS | +50.0% Py / +25.0% Go |

---

## 18-Language Coverage & Blind-Spot Matrix (20,886 Zero-Padding Cases)

![18-Language Coverage and Blind-Spot Matrix](charts/language_blindspot_matrix.svg)

| Language | Total Cases | Semgrep `p/default` (J) | Semgrep `sec-audit` (J) | Batou default (J) | Batou `--with-regex` (J) | CodeQL 2.27 (J) | Bandit / Gosec (J) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`asm`** | 24 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`bash`** | 458 | 0.0% | 0.0% | +0.9% | +1.3% | — | — |
| **`c`** | 1,492 | 0.0% | +0.7% | +10.0% | +14.6% | — | — |
| **`cpp`** | 2,212 | 0.0% | 0.0% | +7.3% | +8.8% | — | — |
| **`csharp`** | 1,468 | +2.2% | +1.8% | +11.0% | +23.3% | — | — |
| **`go`** | 1,410 | +24.1% | +23.0% | +40.4% | +45.7% | — | +21.4% |
| **`hcl`** | 26 | +38.5% | +23.1% | 0.0% | 0.0% | — | — |
| **`html`** | 20 | +10.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`java`** | 4,200 | +33.8% | +34.8% | +41.4% | +64.3% | +41.9% | — |
| **`javascript`** | 1,638 | +6.2% | +5.9% | +17.1% | +35.6% | +9.2% | — |
| **`json`** | 20 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`php`** | 1,618 | +5.7% | +2.8% | +20.2% | +28.4% | — | — |
| **`php_only`** | 24 | 0.0% | 0.0% | 0.0% | +25.0% | — | — |
| **`python`** | 3,428 | +13.9% | +15.6% | +24.4% | +48.4% | +7.4% | +25.8% |
| **`rust`** | 1,346 | 0.0% | 0.0% | +14.6% | +24.1% | — | — |
| **`sql`** | 20 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`toml`** | 20 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`typescript`** | 1,462 | +5.5% | +4.8% | +3.7% | +25.7% | +8.8% | — |

---

## Reproducing & Running the Anti-Cheat Audit

```bash
git clone https://github.com/ironoak-sec/ironoak-sast-bench.git
cd ironoak-sast-bench

# 1. Fetch pinned external corpora (BenchProctor 14K + OWASP Java/Python + NIST Juliet)
python3 scripts/fetch_corpora.py --all-external

# 2. Split NIST Juliet C# into pure TP/TN files (1,326 cases)
python3 scripts/prepare_juliet_csharp.py

# 3. Verify all 20,886 cases & run the automated anti-cheat audit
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
- **CASTLE-C250 (`corpora/castle_c250/`):** MIT License, [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) commit `c7391c9e` ([`corpora/castle_c250/LICENSE.castle`](corpora/castle_c250/LICENSE.castle)).
- **Batou Testdata (`corpora/batou/`):** MIT License, [`turenlabs/batou`](https://github.com/turenlabs/batou) commit `080cfa8e` ([`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou)).
- **OWASP BenchmarkJava / BenchmarkPython (fetched externally):** GPL-2.0 / GPL-3.0, [`OWASP-Benchmark`](https://github.com/OWASP-Benchmark).
- **NIST Juliet Test Suites (fetched externally):** Public Domain (NIST / NSA CAS), pinned in [`corpora/sources.json`](corpora/sources.json).
