# Ironoak SAST Benchmark Suite (`ironoak-sast-bench`)

> **A reproducible, anti-cheat–audited, SARIF 2.1.0–native polyglot SAST benchmark spanning ALL 18 Ironoak languages — 32,390 labeled TP/FP cases (31,300 strictly independent; 1,400–4,200 cases per language) unifying BenchProctor (21 real-world frameworks), OWASP BenchmarkJava & BenchmarkPython, NIST Juliet C#, peer-reviewed CASTLE-C250, Batou's suites, and original multi-framework & cross-file challenges as the scientific foundation for [Ironoak SAST](https://github.com/ironoak-sec).**

---

## Why This Benchmark Exists

Most SAST evaluations either test toy single-file patterns (hiding cross-file and sanitizer failures), over-index on Java/Python while starving systems/web/config languages, or evaluate a tool against its own regression tests. `ironoak-sast-bench` fixes all three:

- **Balanced 18-language coverage at OWASP scale:** Every built-in [Ironoak](https://github.com/ironoak-sec/ironoak) language mode (`asm`, `bash`, `c`, `cpp`, `csharp`, `go`, `hcl`, `html`, `java`, `javascript`, `json`, `php`, `php_only`, `python`, `rust`, `sql`, `toml`, `typescript`) has **1,400 to 4,200 labeled TP/FP cases** (`16,102` vulnerable / `16,288` safe).
- **Real-world frameworks & API generations:** Integrates **BenchProctor `2026.11.22.1`** (Apache-2.0) covering Spring Boot, Jakarta EE, Django, FastAPI, Flask, Express, Koa, NestJS, Gin, `net/http`, Axum, Actix-web, Laravel, Symfony, C++ `httplib`, C, and Bash, alongside **OWASP Benchmark**, **NIST Juliet C#** (cleanly split into pure Bad/Good files), and **CASTLE-C250**.
- **Explicit in-sample isolation (`independent_overall`):** [`scripts/evaluate.py`](scripts/evaluate.py) always reports a **Strictly Independent** aggregate (`n = 31,300`, excluding Batou's own `batou_bench` & `batou_cve` tracks) so no tool's score can be inflated by its own vendored test suite.
- **Zero-dependency SARIF 2.1.0 evaluator:** Computes Strict CWE-Aware and Relaxed TPR, FPR, Precision, F1, Youden's Index (`J = TPR - FPR`), and scan throughput.

![Corpus Coverage Overview](charts/corpus_overview.svg)

---

## Benchmark Tracks (10 Tracks · 32,390 Cases · All 18 Languages)

| Track | Independence | Source & License | Cases (Vuln / Safe) | Languages & Frameworks |
| :--- | :---: | :--- | :---: | :--- |
| **`benchproctor`** | **Independent** | [`TheAuditorTool/BenchProctor`](https://github.com/TheAuditorTool/BenchProctor) `@0887c7d1` (Apache-2.0, fetched) | **14,012** (7,006 / 7,006) | 10 langs · 21 framework targets: Spring Boot, Jakarta EE, Django, FastAPI, Flask, Express, Koa, NestJS, Gin, `net/http`, Axum, Actix-web, Laravel, Symfony, C++ `httplib`, C, Bash |
| **`polyglot_extended`** | **Independent** | [`scripts/build_extended_polyglot.py`](scripts/build_extended_polyglot.py) (MIT, deterministic generator) | **10,240** (5,120 / 5,120) | 8 langs: Terraform/HCL (AWS/GCP/Azure/K8s/Cloudflare/Vault), `php_only` (PDO/Laravel/Symfony/Doctrine/PSR-7/Guzzle), Bash (CI/Docker/K8s/systemd/AWS/cron), SQL (6 dialects), HTML (6 UI contexts), JSON (6 schemas), TOML (6 ecosystems), GAS ASM (x86_64/AArch64 SysV/Mach-O/ELF) |
| **`owasp_java`** | **Independent** | [`OWASP-Benchmark/BenchmarkJava`](https://github.com/OWASP-Benchmark/BenchmarkJava) `@10dfcc54` (GPL-2.0, fetched) | **2,740** (1,415 / 1,325) | Java (`expectedresults-1.2.csv`, 11 CWE categories) |
| **`ironoak_polyglot`** | **Independent** | [`scripts/build_polyglot_corpus.py`](scripts/build_polyglot_corpus.py) (MIT, in-repo) | **1,460** (730 / 730) | 15 langs in-repo core (Express TS/JS, Go `net/http`, Rust, C++, C#, PHP, `php_only`, Bash, HCL, SQL, HTML, JSON, TOML, ASM) |
| **`juliet_csharp`** | **Independent** | [`NIST Juliet C#`](https://github.com/snyk-schmidtty/juliet-test-suite-csharp) `@adf33141` split via [`scripts/prepare_juliet_csharp.py`](scripts/prepare_juliet_csharp.py) (Public Domain) | **1,326** (663 / 663) | C# across 17 security CWEs (cleanly split into standalone `*_bad.cs` TP and `*_good.cs` TN files) |
| **`owasp_python`** | **Independent** | [`OWASP-Benchmark/BenchmarkPython`](https://github.com/OWASP-Benchmark/BenchmarkPython) `@f1291485` (GPL-3.0, fetched) | **1,230** (452 / 778) | Python (`expectedresults-0.1.csv`) |
| **`castle_c250`** | **Independent** | [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) `@c7391c9e` (MIT, vendored) | **250** (150 / 100) | Peer-reviewed C benchmark across 25 CWEs (memory safety, UAF, OOB, format strings, injection, secrets) |
| **`ironoak_challenge`** | **Independent** | Original hand-crafted hard suite (MIT, in-repo) | **42** (21 / 21) | 10 langs: 3-file cross-module wrappers, secondary-parse unknown wrappers, bitmask sanitizer traps, CFG allowlist guards |
| **`batou_bench`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **996** (498 / 498) | C, C++, C#, Go, JS, PHP, Rust (excluded from `independent_overall`) |
| **`batou_cve`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **94** (47 / 47) | Go, Java, JS, PHP, Python paired CVEs (excluded from `independent_overall`) |

> **Fast clone & clean licensing:** Git tracks only the **2,842 MIT-licensed in-repo cases** (`ironoak_polyglot`, `castle_c250`, `ironoak_challenge`, `batou_bench`, `batou_cve`) with upstream licenses preserved. All large external suites (`benchproctor`, `owasp_java`, `owasp_python`, `juliet_csharp`, `polyglot_extended`) materialize deterministically into gitignored `corpora/external/` in under a minute via `scripts/fetch_corpora.py`.

---

## Anti-Cheating & Fairness Controls

Every evaluated scanner was audited for harness bias, silent skips, and label contamination:

1. **In-Sample Isolation (`independent_overall`, `n = 31,300`):** Excludes Batou's own `batou_bench` (996) and `batou_cve` (94) suites. Adding BenchProctor, Juliet C#, and CASTLE-C250 exposes how sharply OWASP-tuned rules drop on unseen real frameworks (`+88.5%` on `batou_bench` → `+20.4%` on `benchproctor`, `+15.5%` on `juliet_csharp`, `+3.3%` on `castle_c250`).
2. **Semgrep `--no-git-ignore` Fix:** Because `corpora/external/` is gitignored, Semgrep silently skipped `juliet-csharp-split` and `ironoak-polyglot-extended` until `--no-git-ignore` was added to [`scripts/run_semgrep.py`](scripts/run_semgrep.py). All reported Semgrep numbers scan 100% of all 32,414 files.
3. **Batou Neutral Directory Staging:** Batou automatically skips directories named `external/` or `testcode/`. Every external track is staged into neutral temp paths before invoking `batou scan --sarif --no-callgraph` and SARIF URIs are remapped back.
4. **NIST Juliet C# Bad/Good File Splitting:** Standard Juliet C# files contain both `Bad()` and `Good()` in the same file. [`scripts/prepare_juliet_csharp.py`](scripts/prepare_juliet_csharp.py) splits them cleanly into pure `*_bad.cs` (TP) and `*_good.cs` (TN) files with zero label contamination and **0 syntax errors** in Ironoak.
5. **CodeQL Fairness & Transparency:** TypeScript challenge and polyglot files wire authentic Express `app.get(...)` routes and `pg.Pool` (lifting CodeQL JS/TS on the 3-file cross-module TS SQLi challenge from `0%` to `100%` at `0%` FPR). CodeQL Java uses `--build-mode=none` with Maven `pom.xml` resolution (`+53.3%` on OWASP Java; `+3.8%` on BenchProctor's 6 multi-POM Spring/Jakarta generations where compiled bytecode/dependencies would improve CodeQL's recall further).
6. **Gosec Full Go Compilation & SARIF CWE Extraction:** All 120 `ironoak_polyglot/go` files pass `go vet ./...`, all 4 BenchProctor Go modules are scanned from their own module roots, and [`scripts/evaluate.py`](scripts/evaluate.py) reads Gosec's SARIF 2.1.0 `rule.relationships` CWE IDs.
7. **Zero-Error Parse Verification:** All 10,240 `polyglot_extended` files, 1,460 `ironoak_polyglot` files (including 120 tagless `php_only` files), 1,326 split `juliet_csharp` files, 250 `castle_c250` files, 67 `ironoak_challenge` files, and 2,791 `owasp_java` files parse with **0 syntax errors** in Ironoak's assembly parser.

---

## Multi-Tool Empirical Leaderboard (32,390 Cases · 5 Tools · 9 Configs)

![Strictly Independent Multi-Tool SAST Accuracy Quadrant](charts/owasp_roc_quadrant.svg)

### Strictly Independent Scorecard (Strict CWE-Aware Scoring)

| Tool & Configuration | Independent Scope | Scan Time | Throughput | Indep. TPR | Indep. FPR | Indep. F1 | **Indep. Youden (J)** | All-Track J (`n`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **CodeQL `2.27.6` (Java `security-extended`)**\* | Java (`n = 4,180`) | 230.4 s | 18.1 f/s | 58.1% | 21.1% | 65.2% | **+37.0%** | +37.0% (4,180) |
| **Bandit `1.9.4`** | Python (`n = 3,398`) | **4.2 s** | **825.2 f/s** | 34.2% | 8.5% | 47.4% | **+25.8%** | +25.8% (3,428) |
| **Batou `080cfa8e` (`--with-regex`)** | All 18L (`n = 31,300`) | 37.5 s | 864.5 f/s | 38.6% | 14.2% | 50.5% | **+24.4%** | +26.6% (32,390) |
| **Gosec `2.30.0`** | Go (`n = 1,328`) | 33.6 s | 45.3 f/s | 33.3% | 9.9% | 46.5% | **+23.3%** | +25.8% (1,518) |
| **Batou `080cfa8e` (default dataflow)** | All 18L (`n = 31,300`) | 54.0 s | 600.5 f/s | 21.4% | 7.9% | 33.1% | **+13.5%** | +15.6% (32,390) |
| **CodeQL `2.27.6` (JS/TS `security-extended`)** | JS/TS (`n = 3,166`) | 51.6 s | 65.2 f/s | 17.1% | **5.2%** | 28.0% | **+11.9%** | +12.2% (3,364) |
| **Semgrep OSS `1.165.0` (`p/default`)** | All 18L (`n = 31,300`) | 137.3 s | 236.1 f/s | 19.0% | 8.2% | 29.9% | **+10.8%** | +11.0% (32,390) |
| **Semgrep OSS `1.165.0` (`sec-audit+owasp+cwe25`)** | All 18L (`n = 31,300`) | 83.8 s | 386.7 f/s | 16.5% | 6.1% | 26.9% | **+10.3%** | +10.5% (32,390) |
| **CodeQL `2.27.6` (Python `security-extended`)** | Python (`n = 3,398`) | 40.9 s | 84.0 f/s | 15.0% | 7.9% | 24.1% | **+7.1%** | +7.4% (3,428) |

*\*CodeQL Java uses `--build-mode=none`: `+53.3%` on OWASP Java (`2,740`), `+3.8%` on BenchProctor's 6 multi-POM Spring/Jakarta targets (`1,440`).*

---

## Generalization Collapse Across Strictly Independent Tracks

![Generalization Collapse Across 6 Strictly Independent Benchmark Tracks](charts/semgrep_challenge_gaps.svg)

| Track (Cases) | Semgrep `p/default` | Semgrep `sec-audit` | Batou default | Batou `--with-regex` | CodeQL 2.27 | Bandit / Gosec |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`owasp_java`** (2,740 Java) | +46.5% | +47.9% | +55.5% | **+85.7%** | +53.3% | — |
| **`owasp_python`** (1,230 Py) | +14.2% | +18.3% | +34.5% | **+87.9%** | +2.6% | +36.9% (Bandit) |
| **`benchproctor`** (14,012 · 10L · 21 FWs) | **+6.0%** | **+5.9%** | **+11.7%** | **+20.4%** | +7.7%\* *(Py +9.8%, JS/TS +8.2%, Java +3.8%)* | +19.6% Py / +17.3% Go |
| **`juliet_csharp`** (1,326 C# · 17 CWEs) | **0.0%** *(4.1% / 4.1%)* | **0.0%** *(4.8% / 4.8%)* | +3.0% | **+15.5%** | — | — |
| **`castle_c250`** (250 C · 25 CWEs) | **0.0%** | **-4.3%** | +3.7% | **+3.3%** | — | — |
| **`ironoak_polyglot`** (1,460 · 15L) | +21.9% | +17.8% | +27.4% | **+53.4%** | +50.0%\* *(JS/TS, **0% FPR**)* | +83.3%\* (Gosec, Go) |
| **`polyglot_extended`** (10,240 · 8L) | **+7.0%** | **+5.9%** *(0% FPR)* | +2.3% | +4.7% | — | — |
| **`ironoak_challenge`** (42 hard) | +33.3% | +19.1% | +33.3% | **+52.4%** | +50.0% Py / +33.3% JS-TS | +50.0% Py / +25.0% Go |

**The core empirical finding:** Every single existing open-source SAST tool suffers a massive generalization drop once tested outside classic OWASP Java/Python servlets — falling to **`+6.0%`–`+20.4%` Youden** on BenchProctor's 14,012 real-framework cases, **`0.0%`–`+15.5%`** on NIST Juliet C#, and **`-4.3%`–`+3.7%`** on peer-reviewed CASTLE-C250.

---

## 18-Language Coverage & Blind-Spot Matrix (32,390 Cases)

![18-Language Coverage and Blind-Spot Matrix](charts/language_blindspot_matrix.svg)

| Language | Total Cases | Semgrep `p/default` (J) | Semgrep `sec-audit` (J) | Batou default (J) | Batou `--with-regex` (J) | CodeQL 2.27 (J) | Bandit / Gosec (J) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`asm`** | 1,420 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`bash`** | 1,502 | 0.0% | 0.0% | +18.6% | +21.3% | — | — |
| **`c`** | 1,492 | 0.0% | +0.7% | +10.0% | +14.0% | — | — |
| **`cpp`** | 2,292 | 0.0% | 0.0% | +7.6% | +11.9% | — | — |
| **`csharp`** | 1,548 | +4.7% | +4.3% | +10.5% | +24.7% | — | — |
| **`go`** | 1,518 | +28.3% | +26.1% | +43.5% | +48.4% | — | +25.8% |
| **`hcl`** | 1,422 | +46.6% | +43.6% | 0.0% | 0.0% | — | — |
| **`html`** | 1,400 | +10.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`java`** | 4,200 | +33.8% | +34.8% | +41.4% | +64.3% | +37.0% | — |
| **`javascript`** | 1,758 | +8.1% | +7.7% | +21.6% | +40.1% | +10.8% | — |
| **`json`** | 1,400 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`php`** | 1,698 | +6.6% | +5.1% | +22.7% | +30.6% | — | — |
| **`php_only`** | 1,440 | 0.0% | 0.0% | 0.0% | +25.0% | — | — |
| **`python`** | 3,428 | +13.9% | +15.6% | +24.4% | +48.4% | +7.4% | +25.8% |
| **`rust`** | 1,466 | 0.0% | 0.0% | +17.5% | +27.6% | — | — |
| **`sql`** | 1,400 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`toml`** | 1,400 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`typescript`** | 1,606 | +7.1% | +6.5% | +4.5% | +29.3% | +13.7% | — |

---

## Reproducing the Full 32,390-Case Suite & Scoring Any SAST Tool

```bash
git clone https://github.com/ironoak-sec/ironoak-sast-bench.git
cd ironoak-sast-bench

# 1. Fetch pinned external corpora (BenchProctor 14K + OWASP Java/Python + NIST Juliet)
python3 scripts/fetch_corpora.py --all-external

# 2. Materialize split NIST Juliet C# (1,326 cases) & extended 8-language polyglot suite (10,240 cases)
python3 scripts/prepare_juliet_csharp.py
python3 scripts/build_extended_polyglot.py

# 3. Verify all 32,390 indexed cases across all 18 Ironoak languages
python3 scripts/evaluate.py --summary

# 4. Evaluate ANY SARIF 2.1.0 SAST tool (prints Overall + Strictly Independent Only)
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

- **Ironoak Polyglot, Extended Polyglot, Challenge Suites, and SARIF evaluator:** MIT License ([`LICENSE`](LICENSE)).
- **BenchProctor `2026.11.22.1` (fetched externally):** Apache-2.0 License, [`TheAuditorTool/BenchProctor`](https://github.com/TheAuditorTool/BenchProctor) commit `0887c7d1`.
- **CASTLE-C250 (`corpora/castle_c250/`):** MIT License, [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) commit `c7391c9e` ([`corpora/castle_c250/LICENSE.castle`](corpora/castle_c250/LICENSE.castle)).
- **Batou Testdata (`corpora/batou/`):** MIT License, [`turenlabs/batou`](https://github.com/turenlabs/batou) commit `080cfa8e` ([`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou)).
- **OWASP BenchmarkJava / BenchmarkPython (fetched externally):** GPL-2.0 / GPL-3.0, [`OWASP-Benchmark`](https://github.com/OWASP-Benchmark).
- **NIST Juliet Test Suites (fetched externally):** Public Domain (NIST / NSA CAS), pinned in [`corpora/sources.json`](corpora/sources.json).
