# Ironoak SAST Benchmark Suite (`ironoak-sast-bench`)

> **A reproducible, anti-cheat–audited, SARIF 2.1.0–native polyglot SAST evaluation benchmark spanning ALL 18 Ironoak languages (6,812 labeled TP/FP cases, 5,722 strictly independent) — uniting OWASP BenchmarkJava, OWASP BenchmarkPython, peer-reviewed CASTLE-C250, Batou's polyglot & CVE suites, and original 15-language + cross-file challenges as the scientific data foundation for [Ironoak SAST](https://github.com/ironoak-sec).**

---

## Why This Benchmark Exists

Most SAST evaluations either test toy single-file patterns (hiding cross-file and sanitizer failures), measure only 1–2 languages (hiding massive polyglot blind spots), or score a tool on its own regression tests (in-sample overfitting). `ironoak-sast-bench` fixes all three problems:

- **Full 18-language coverage** matching every built-in language mode in [Ironoak](https://github.com/ironoak-sec/ironoak): `asm`, `bash`, `c`, `cpp`, `csharp`, `go`, `hcl`, `html`, `java`, `javascript`, `json`, `php`, `php_only`, `python`, `rust`, `sql`, `toml`, and `typescript`.
- **6,812 labeled true-positive and negative-control test cases** (`3,313` vulnerable / `3,499` safe), with **at least 60 strictly independent cases in every single one of the 18 languages**.
- **Explicit separation of Strictly Independent (`n = 5,722`) vs. In-Sample (`n = 1,090`) tracks** inside [`scripts/evaluate.py`](scripts/evaluate.py) so no tool's score can be inflated by its own vendored test suite.
- **Zero-dependency SARIF 2.1.0 evaluator** computing Strict CWE-Aware and Relaxed TPR, FPR, Precision, F1, and Youden's Index (`J = TPR - FPR`), plus scan throughput.

![Corpus Coverage Overview](charts/corpus_overview.svg)

---

## Benchmark Tracks (7 Tracks · All 18 Ironoak Languages)

| Track | Independence | Source & License | Cases (Vuln / Safe) | Languages | What It Tests |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **`owasp_java`** | **Independent** | [`OWASP-Benchmark/BenchmarkJava`](https://github.com/OWASP-Benchmark/BenchmarkJava) `@10dfcc54` (GPL-2.0, fetched) | **2,740** (1,415 / 1,325) | Java | Official OWASP Benchmark for Java (`expectedresults-1.2.csv`) across 11 CWE categories |
| **`ironoak_polyglot`** | **Independent** | Original deterministic generator [`scripts/build_polyglot_corpus.py`](scripts/build_polyglot_corpus.py) (MIT, in-repo) | **1,460** (730 / 730) | ASM, Bash, C++, C#, Go, HCL, HTML, JS, JSON, PHP, `php_only`, Rust, SQL, TOML, TS | Balanced 50/50 idiomatic TP/FP suite covering all 15 non-Java/Py/C Ironoak language modes (Express, `net/http`, PDO, Terraform, PL/SQL, GAS, JSON/TOML/HTML security) |
| **`owasp_python`** | **Independent** | [`OWASP-Benchmark/BenchmarkPython`](https://github.com/OWASP-Benchmark/BenchmarkPython) `@f1291485` (GPL-3.0, fetched) | **1,230** (452 / 778) | Python | Official OWASP Benchmark for Python (`expectedresults-0.1.csv`) |
| **`castle_c250`** | **Independent** | [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) `@c7391c9e` (MIT, vendored) | **250** (150 / 100) | C | Peer-reviewed academic C benchmark spanning 25 CWEs (memory safety, UAF, double-free, OOB, format strings, integer overflow, path traversal, CMDi, SQLi, secrets) |
| **`ironoak_challenge`** | **Independent** | Original hand-crafted suite (MIT, in-repo) | **42** (21 / 21) | Bash, C, C#, Go, HCL, Java, PHP, Python, Rust, TypeScript | **Hard architectural traps:** 3-file cross-module wrappers, unknown custom wrappers (secondary-parse SQL/Bash/HTML sinks), wrong-context bitmask sanitizers, dominating CFG allowlist guards |
| **`batou_bench`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **996** (498 / 498) | C, C++, C#, Go, JavaScript, PHP, Rust | Polyglot OWASP-style TP/FP benchmark (excluded from `independent_overall`) |
| **`batou_cve`** | *In-sample for Batou* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **94** (47 / 47) | Go, Java, JavaScript, PHP, Python | Paired historical CVEs (`vuln/` vs. `safe/`, excluded from `independent_overall`) |
| **Optional External** | **Independent** | Public Domain **NIST Juliet** C/C++, C#, PHP pinned in [`corpora/sources.json`](corpora/sources.json) | *On-demand* | C, C++, C#, PHP | Available via `scripts/fetch_corpora.py --juliet` for multi-thousand-case expansion |

> **License hygiene:** All **2,842 in-repo cases** (`ironoak_polyglot`, `castle_c250`, `ironoak_challenge`, `batou_bench`, `batou_cve`) are MIT-licensed with upstream attribution preserved ([`corpora/castle_c250/LICENSE.castle`](corpora/castle_c250/LICENSE.castle), [`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou)). GPL-licensed OWASP BenchmarkJava/Python and Public Domain NIST Juliet repositories are fetched cleanly on demand at pinned commit SHAs into gitignored `corpora/external/`.

---

## Anti-Cheating & Fairness Controls

Every tool in this benchmark was audited for harness bias, in-sample leakage, and parser/build handicaps before publishing results:

1. **In-Sample Isolation (`independent_overall`):** `batou_bench` (996) and `batou_cve` (94) originate from Batou's own repo. Our evaluator explicitly computes a **Strictly Independent** aggregate (`n = 5,722`) excluding Batou's tracks — exposing Batou's sharp generalization drop from `+88.5%` on `batou_bench` down to `+3.3%` on `castle_c250` and `+52.6%` on `ironoak_polyglot`.
2. **Batou Vendor-Directory Skip Neutralized:** Batou automatically skips directories named `external/` and `testcode/`, which would silently yield `0%` on OWASP corpora. Our runner stages OWASP BenchmarkPython and BenchmarkJava into neutral temporary directories before invoking `batou scan --sarif --no-callgraph` and remaps SARIF URIs back.
3. **CodeQL TypeScript Express Route Wiring:** Bare `export function handler(req: any)` stubs are not recognized as HTTP `RemoteFlowSource`s by CodeQL JS/TS. All TypeScript challenge and polyglot files wire authentic Express `app.get(...)` routes and `pg.Pool` — lifting CodeQL JS/TS on our 3-file cross-module TypeScript SQLi challenge from `0.0%` to **`100.0%` TPR / `0.0%` FPR** (`+100.0%` Youden) and achieving **`0.0%` FPR (100% precision)** across all 280 JS/TS polyglot cases.
4. **CodeQL Java Maven Dependency Resolution:** CodeQL Java (`codeql/java-queries@1.12.2`, `--build-mode=none`) is invoked from OWASP BenchmarkJava's Maven `pom.xml` root (resolving 132 classpath entries and scanning `2,767/2,767` Java files cleanly). CodeQL Python was also cross-checked with an isolated `--source-root=corpora/external/owasp-benchmark-python`, confirming identical `+2.6%` Youden.
5. **Gosec Full Go Compilation & SARIF CWE Parsing:** All 120 `ironoak_polyglot/go` files live in a single valid `package polyglot` module (`go.mod`) verified by `go vet ./...`, and [`scripts/evaluate.py`](scripts/evaluate.py) parses Gosec's SARIF 2.1.0 `rule.relationships[].target.id` CWE references cleanly (`100.0%` TPR / `+83.3%` Youden on `ironoak_polyglot/go`).
6. **Zero-Error Syntax Verification:** Every generated case in `ironoak_polyglot` (1,460 files, including all 120 tagless `php_only` files in `php_only` mode), `castle_c250` (250 C files), `ironoak_challenge` (67 files), and `owasp_java` (2,791 Java files) parses with **0 syntax errors** in Ironoak's assembly parser.

---

## Multi-Tool Empirical Leaderboard (5 Tools · 9 Configurations)

All baselines were executed through the exact same **SARIF 2.1.0** evaluator ([`scripts/evaluate.py`](scripts/evaluate.py)), with scorecards checked into [`results/`](results/).

![Strictly Independent Multi-Tool SAST Accuracy Quadrant](charts/owasp_roc_quadrant.svg)

### Strictly Independent Scorecard (Strict CWE-Aware Scoring)

| Tool & Configuration | Independent Scope | Scan Time | Throughput | Indep. TPR | Indep. FPR | Indep. F1 | **Indep. Youden (J)** | All-Track J (`n`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Gosec `2.30.0`** | Go (`n = 128`) | 4.03 s | 80.0 f/s | 98.4% | 18.8% | 90.6% | **+79.7%** | +57.9% (318) |
| **Batou `080cfa8e` (`--with-regex`)**\* | All 18 langs (`n = 5,722`) | 17.49 s | 390.9 f/s | 79.8% | 6.0% | 85.8% | **+73.9%** | +76.2% (6,812) |
| **CodeQL `2.27.6` (Java `security-extended`)** | Java (`n = 2,740`) | 123.33 s | 22.2 f/s | 84.7% | 31.5% | 79.1% | **+53.3%** | +53.3% (2,740) |
| **CodeQL `2.27.6` (JS/TS `security-extended`)** | JS/TS (`n = 286`) | 55.39 s | 8.8 f/s | 49.6% | **0.0%** | 66.4% | **+49.6%** | +35.9% (484) |
| **Batou `080cfa8e` (default dataflow)**\* | All 18 langs (`n = 5,722`) | 16.37 s | 417.6 f/s | 45.5% | 3.1% | 61.1% | **+42.3%** | +47.5% (6,812) |
| **Bandit `1.9.4`** | Python (`n = 1,238`) | **2.31 s** | **550.4 f/s** | 45.6% | 8.3% | 57.1% | **+37.3%** | +36.9% (1,268) |
| **Semgrep OSS `1.165.0` (`p/default`)** | All 18 langs (`n = 5,722`) | 59.95 s | 114.0 f/s | 56.9% | 22.9% | 62.7% | **+34.0%** | +30.8% (6,812) |
| **Semgrep OSS `1.165.0` (`sec-audit+owasp+cwe25`)** | All 18 langs (`n = 5,722`) | 26.93 s | 253.8 f/s | 55.3% | 21.6% | 62.0% | **+33.8%** | +30.5% (6,812) |
| **CodeQL `2.27.6` (Python `security-extended`)** | Python (`n = 1,238`) | 39.40 s | 32.3 f/s | 13.8% | 10.9% | 20.9% | **+2.9%** | +4.1% (1,268) |

*\*Note: Batou's independent total includes OWASP Java (`+85.7%`) and OWASP Python (`+92.2%`), which Batou's rules were explicitly tuned against; its relaxed-mode FPR across all 6,812 cases rises from `12.5%` (default) to `43.7%` (`--with-regex`).*

*(Speed context: Ironoak's zero-dependency assembly parser + Semantic IR builder `ironoak-ir` parses and extracts symbols, imports, calls, and CFGs across all 1,460 polyglot files in **0.65 s** [2,240 files/s] and all 250 CASTLE-C250 files in **0.09 s** [2,870 files/s], with 0 parse errors.)*

---

## Generalization Across All 5 Strictly Independent Tracks

![SAST Accuracy Across All 5 Strictly Independent Benchmark Tracks](charts/semgrep_challenge_gaps.svg)

| Track (Cases) | Semgrep `p/default` | Semgrep `sec-audit` | Batou default | Batou `--with-regex` | CodeQL 2.27 | Bandit / Gosec |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`owasp_java`** (2,740 Java) | +46.5% *(88.2% / 41.7%)* | +47.9% *(86.5% / 38.6%)* | +55.5% | **+85.7%** | +53.3% *(84.7% / 31.5%)* | — |
| **`owasp_python`** (1,230 Py) | +14.0% | +18.1% | +38.8% | **+92.2%** | +2.6% | +37.0% (Bandit) |
| **`ironoak_polyglot`** (1,460, 15L) | +21.9% | +17.8% | +27.4% | **+53.4%** | +50.0%\* *(JS/TS, **0% FPR**)* | +83.3%\* (Gosec, Go) |
| **`castle_c250`** (250 C, 25 CWEs) | **0.0%** | **-4.3%** | +3.7% | **+3.3%** *(29.3% / 26.0%)* | — | — |
| **`ironoak_challenge`** (42 hard) | +33.3% | +19.1% | +33.3% | **+52.4%** *(81.0% / 28.6%)* | +50.0% Py / +33.3% JS-TS | +50.0% Py / +25.0% Go |

Key empirical takeaways:
- **Peer-reviewed C memory & systems safety (`castle_c250`) collapses every general scanner:** Semgrep `p/default` scores `0.0%`, Semgrep `sec-audit` scores **`-4.3%`** (more false positives than true positives), and Batou scores only `+3.3%`–`+3.7%`.
- **Precision vs. Latency vs. Coverage trade-off:** CodeQL achieves **0.0% FPR** on our 280 JS/TS polyglot cases and **+100.0%** on 3-file cross-module TypeScript & Python wrappers, but takes `218 s` combined across just Java/JS/TS/Python and scores only `+2.6%` on OWASP Python.
- **No existing tool survives unknown custom wrappers or CFG allowlist guards** (`ironoak_challenge`): even CodeQL scores `0.0%` on `secondary_parse_sink` (custom SQL/Bash/HTML sinks) and `cfg_allowlist_guard`.

---

## 18-Language Coverage & Blind-Spot Matrix

![18-Language Coverage and Blind-Spot Matrix](charts/language_blindspot_matrix.svg)

| Language | Total Cases | Indep. Cases | Semgrep `p/default` (J) | Semgrep `sec-audit` (J) | Batou default (J) | Batou `--with-regex` (J) | CodeQL 2.27 (J) | Bandit / Gosec (J) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`asm`** | 60 | 60 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`bash`** | 102 | 102 | 0.0% | 0.0% | +41.2% | +80.4% | — | — |
| **`c`** | 352 | 252 | 0.0% | -2.6% | +16.1% | +26.7% | — | — |
| **`cpp`** | 180 | 80 | 0.0% | 0.0% | +33.3% | +96.7% | — | — |
| **`csharp`** | 222 | 82 | +32.4% | +29.7% | +54.9% | +79.3% | — | — |
| **`go`** | 318 | 128 | +47.2% | +37.1% | +79.9% | +78.0% | — | +57.9% *(+79.7% indep.)* |
| **`hcl`** | 102 | 102 | +60.8% | +19.6% | 0.0% | 0.0% | — | — |
| **`html`** | 80 | 80 | +25.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`java`** | 2,760 | 2,740 | +46.7% | +48.0% | +55.7% | +85.7% | +53.3% | — |
| **`javascript`** | 318 | 120 | +22.0% | +23.3% | +81.8% | +92.5% | +22.6% | — |
| **`json`** | 80 | 80 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`php`** | 258 | 82 | +24.0% | +33.3% | +75.2% | +87.6% | — | — |
| **`php_only`** | 120 | 120 | 0.0% | 0.0% | 0.0% | +100.0% | — | — |
| **`python`** | 1,268 | 1,238 | +14.9% | +18.6% | +40.1% | +92.2% | +4.1% | +36.9% |
| **`rust`** | 266 | 126 | 0.0% | 0.0% | +63.2% | +73.7% | — | — |
| **`sql`** | 80 | 80 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`toml`** | 80 | 80 | 0.0% | 0.0% | 0.0% | 0.0% | — | — |
| **`typescript`** | 166 | 166 | +25.3% | +25.3% | +13.2% | +62.6% | +61.5% | — |

**Zero existing open-source SAST tool covers all 18 Ironoak languages:** Batou has `0%` coverage on `hcl`, `html`, `json`, `sql`, `toml`, and `asm` (and `0%` dataflow on `php_only`); Semgrep OSS has `0%` coverage on 9 of 18 languages (`asm`, `bash`, `c`, `cpp`, `json`, `php_only`, `rust`, `sql`, `toml`); CodeQL covers only 4 of the 18 modes here without custom extractors/build setups.

---

## Reproducing & Evaluating Any SAST Tool

```bash
git clone https://github.com/ironoak-sec/ironoak-sast-bench.git
cd ironoak-sast-bench

# 1. Fetch pinned external OWASP BenchmarkPython + BenchmarkJava (+ optional --juliet)
python3 scripts/fetch_corpora.py --owasp-python --owasp-java

# 2. (Optional) Regenerate the deterministic 1,460-case 15-language polyglot corpus
python3 scripts/build_polyglot_corpus.py

# 3. Inspect unified ground-truth summary (6,812 cases across all 18 languages)
python3 scripts/evaluate.py --summary

# 4. Evaluate ANY SAST tool that emits SARIF 2.1.0 (reports Overall + Independent Only)
python3 scripts/evaluate.py \
  --sarif path/to/tool-output.sarif \
  --tool "MySAST v1.0" \
  --elapsed 1.42 \
  --out results/my_sast.json

# 5. Re-run Semgrep OSS baselines & regenerate all 4 SVG charts
python3 scripts/run_semgrep.py
python3 scripts/generate_charts.py
```

---

## Upstream Attribution & Licenses

- **Ironoak Polyglot & Challenge Suites, scripts, and SARIF evaluator:** MIT License ([`LICENSE`](LICENSE)).
- **CASTLE-C250 (`corpora/castle_c250/`):** MIT License, imported from [`CASTLE-Benchmark/CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) commit `c7391c9e` ([`corpora/castle_c250/LICENSE.castle`](corpora/castle_c250/LICENSE.castle)).
- **Batou Polyglot & Real-CVE Corpora (`corpora/batou/`):** MIT License, imported from [`turenlabs/batou`](https://github.com/turenlabs/batou) commit `080cfa8e` ([`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou)).
- **OWASP BenchmarkPython / BenchmarkJava (fetched externally):** GPL-3.0 / GPL-2.0, fetched at pinned commits from [`OWASP-Benchmark`](https://github.com/OWASP-Benchmark).
- **NIST Juliet Test Suites (optional `--juliet` external fetch):** Public Domain (NIST / NSA CAS), pinned in [`corpora/sources.json`](corpora/sources.json).
