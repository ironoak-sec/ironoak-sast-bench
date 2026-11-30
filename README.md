# Ironoak SAST Benchmark Suite (`ironoak-sast-bench`)

> **A reproducible, SARIF 2.1.0–native polyglot SAST evaluation benchmark unifying OWASP Benchmark, Batou's polyglot & real-CVE suites, and original multi-file cross-language taint challenges — built as the scientific data foundation for [Ironoak SAST](https://github.com/ironoak-sec).**

---

## Why This Benchmark Exists

Most SAST evaluations either test toy single-file regex patterns (hiding cross-file and sanitizer failures) or run a single language (hiding polyglot blind spots). `ironoak-sast-bench` combines **2,362 labeled true-positive and negative-control test cases across 12 languages** (scaling to **5,102 cases** with optional OWASP BenchmarkJava) under one unified ground-truth schema and a zero-dependency **SARIF 2.1.0** evaluator.

![Corpus Coverage Overview](charts/corpus_overview.svg)

---

## Benchmark Tracks

| Track | Source & License | Cases (Vuln / Safe) | Languages | What It Tests |
| :--- | :--- | :---: | :--- | :--- |
| **`ironoak_challenge`** | Original (MIT, in-repo) | **42** (21 / 21) | Bash, C, C#, Go, HCL, Java, PHP, Python, Rust, TypeScript | **Hard architectural cases:** 3-file cross-module wrappers, unknown custom wrappers (secondary-parse SQL/Bash/HTML sinks), wrong-context bitmask sanitizer traps, dominating CFG allowlist guards, and IaC/CLI boundaries |
| **`batou_cve`** | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **94** (47 / 47) | Go, Java, JavaScript, PHP, Python | Paired real-world historical CVEs & classic web vulnerabilities (`vuln/` vs. `safe/` patched counterparts) |
| **`batou_bench`** | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **996** (498 / 498) | C, C++, C#, Go, JavaScript, PHP, Rust | Polyglot OWASP-style TP/FP benchmark covering SQLi, CMDi, XSS, Path Traversal, SSRF, Deserialization, Crypto, XXE, and memory safety |
| **`owasp_python`** | [`OWASP-Benchmark/BenchmarkPython`](https://github.com/OWASP-Benchmark/BenchmarkPython) `@f1291485` (GPL-3.0, fetched) | **1,230** (452 / 778) | Python | Official OWASP Benchmark for Python (`expectedresults-0.1.csv`) |
| **`owasp_java`** *(opt-in)* | [`OWASP-Benchmark/BenchmarkJava`](https://github.com/OWASP-Benchmark/BenchmarkJava) `@10dfcc54` (GPL-2.0, fetched) | **2,740** (1,415 / 1,325) | Java | Official OWASP Benchmark for Java (`--owasp-java`) |

> **License hygiene:** All in-repo corpora (`ironoak_challenge` and `batou`) are MIT-licensed with upstream attribution preserved in [`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou). GPL-licensed OWASP Benchmark repositories are fetched cleanly on demand via pinned commit SHAs in [`corpora/sources.json`](corpora/sources.json) into the gitignored `corpora/external/` directory.

---

## Day-1 Empirical Multi-Tool Leaderboard

Before writing a single line of `ironoak-sast`, we evaluated **5 major SAST tools (8 configurations)** — **Batou**, **Semgrep OSS**, **CodeQL**, **Bandit**, and **Gosec** — through the exact same **SARIF 2.1.0** evaluator ([`scripts/evaluate.py`](scripts/evaluate.py)).

![Multi-Tool SAST Accuracy Quadrant](charts/owasp_roc_quadrant.svg)

### Cross-Tool Baseline Scorecard (Strict CWE-Aware Scoring)

| Tool & Configuration | Evaluated Scope | Scan Time | Overall Strict (TPR / FPR / **Youden J**) | `owasp_python` ($J$) | `batou_bench` ($J$) | `batou_cve` ($J$) | **Held-Out `ironoak_challenge` ($J$)** |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: |
| **Batou `080cfa8e` (`--with-regex`)**\* | All 12 langs (2,362) | **7.27 s** | 95.5% / 6.3% / **+89.2%** *(Relaxed FPR 66.8%)* | **+92.2%**\* | **+88.5%**\* | **+85.1%**\* | **+42.9%** *(TPR 76%, FPR 33%)* |
| **Batou `080cfa8e` (default dataflow)**\* | All 12 langs (2,362) | **7.33 s** | 61.9% / **4.5%** / **+57.4%** | +38.8%\* | +73.5%\* | +76.6%\* | **+28.6%** *(TPR 52%, FPR 24%)* |
| **Semgrep OSS `1.165.0` (`sec-audit+owasp+cwe25`)** | All 12 langs (2,362) | 7.66 s | 26.2% / 9.9% / **+16.3%** | +18.1% | +13.2% | +27.7% | **+19.1%** *(TPR 33%, FPR 14%)* |
| **Semgrep OSS `1.165.0` (`p/default`)** | All 12 langs (2,362) | 8.55 s | 26.5% / 10.9% / **+15.7%** | +14.0% | +14.5% | +23.4% | **+33.3%** *(TPR 52%, FPR 19%)* |
| **Gosec `2.30.0`** | Go only (198) | 8.43 s | 65.7% / 23.2% / **+42.4%** | — | +45.6% (Go) | 0.0% | **+25.0%** *(TPR 75%, FPR 50%)* |
| **Bandit `1.9.4`** | Python only (1,268) | **1.51 s** | 44.0% / 7.6% / **+36.3%** | +36.6% | — | +20.0% | **+50.0%** *(TPR 100%, FPR 50%)* |
| **CodeQL `2.27.6` (JS/TS `security-extended`)** | JS/TS only (204) | 12.83 s | 26.5% / 10.8% / **+15.7%** *(Relaxed J +32.4%)* | — | +17.8% (JS) | 0.0% | **0.0%** |
| **CodeQL `2.27.6` (Python `security-extended`)** | Python only (1,268) | 17.95 s | 15.3% / 11.2% / **+4.1%** | +2.6% | — | +33.3% | **+50.0%** *(TPR 50%, **FPR 0.0%**)* |

*\*Methodology note on Batou: `batou_bench` and `batou_cve` originate from Batou's own test suite, and Batou was tuned against OWASP BenchmarkPython. Consequently, **`ironoak_challenge` (42 cases)** is the true unseen held-out test across all five tools. Note also that Batou's `--with-regex` lifts strict CWE Youden on OWASP/Batou to `+89.2%` while increasing relaxed-mode FPR from `12.8%` to `66.8%` (noisy Layer-1 alerts on safe files).*

*(For speed reference, Ironoak's `ironoak-ir` parses and lowers the entire 3,712-file / 5.20 MB `corpora/` tree into full Semantic IR + 4,601 CFGs in **1.21 s** — `4.31 MB/s`, 6×–15× faster than Batou/Semgrep and 25× faster than CodeQL's Python + JS/TS DB builds.)*

---

## Where Every Existing Tool Struggles (Held-Out Challenge Tiers)

![Held-Out Challenge Suite Breakdown Across 5 SAST Tools](charts/semgrep_challenge_gaps.svg)

No existing tool exceeds **`+50%` Youden** on the unseen `ironoak_challenge` suite — and each failure mode directly motivates Ironoak SAST's architecture:

| Challenge Tier | Semgrep `p/default` | Batou default / `--with-regex` | CodeQL (Py) | Gosec (Go) | Architectural Root Cause |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`cross_file_wrapper`** (12) | +50.0% | +16.7% / +33.3% | **+100.0%** | 0.0% | Single-file tools miss multi-hop wrappers or over-fire on safe wrappers; CodeQL solves it via inter-procedural Datalog at 18s+ latency. |
| **`secondary_parse_sink`** (10) | +20.0% | +20.0% / +40.0% | **0.0%** | **0.0%** | **Universal blind spot:** even CodeQL is 0% on unknown custom wrappers (`acme_wire.dispatch_frame`, `corpBus.Invoke`, `raw_sql_bridge`) without secondary SQL/Bash/HTML parsing. |
| **`bitmask_sanitizer`** (8) | +25.0% | +25.0% / +50.0% | **+100.0%** | **+100.0%** | Pattern/boolean taint misfires on type narrowing (`int()`, `intval()`, `parseInt()`) or misclassifies XSS vs. SQLi sanitizers. |
| **`cfg_allowlist_guard`** (6) | **0.0%** | +33.3% / +33.3% | **0.0%** | **0.0%** | Without path-sensitive CFG dominance analysis, a dominating `if x not in (...) { return }` looks identical to a missing-return bug. |
| **`polyglot_infra_cli`** (6) | +66.7% | +66.7% / +66.7% | — | — | Mixed C#, Bash `eval`, and Terraform/HCL coverage requires a unified polyglot IR. |

---

## Scoring Methodology

[`scripts/evaluate.py`](scripts/evaluate.py) implements two transparent scoring modes over standard **SARIF 2.1.0**:

1. **Strict CWE-Aware Scoring (Primary Metric):** A finding counts as a True Positive (or False Positive on a negative control) only if it fires on the test case's files **and** its CWE (from `rule.properties.tags`, `cwe`, `taxa`, message, or rule ID) belongs to the case's canonical CWE equivalence family (e.g., `sqli = {CWE-89, CWE-564}`, `cmdi = {CWE-77, CWE-78, CWE-88}`, `pathtraver = {CWE-22, CWE-23, CWE-36, CWE-73}`).
2. **Relaxed Detection Scoring (Secondary Metric):** Any security finding emitted on the test case's files counts as a detection.
3. **Headline Metric — Youden's Index ($J = \text{TPR} - \text{FPR}$):** Official OWASP Benchmark score ranging from `-100%` to `+100%`, where random guessing scores `0%` and a perfect detector (`TPR = 100%`, `FPR = 0%`) scores `+100%`.

---

## Reproducing & Evaluating Any SAST Tool

```bash
git clone https://github.com/ironoak-sec/ironoak-sast-bench.git
cd ironoak-sast-bench

# 1. Fetch pinned external OWASP BenchmarkPython (+ optional --owasp-java)
python3 scripts/fetch_corpora.py --owasp-python

# 2. Inspect unified ground-truth summary (2,362 cases)
python3 scripts/evaluate.py --summary

# 3. Evaluate ANY SAST tool that emits SARIF 2.1.0
python3 scripts/evaluate.py \
  --sarif path/to/tool-output.sarif \
  --tool "MySAST v1.0" \
  --elapsed 1.42 \
  --out results/my_sast.json

# 4. Re-run the Semgrep OSS baseline & regenerate SVG charts
python3 scripts/run_semgrep.py
python3 scripts/generate_charts.py
```

---

## Upstream Attribution & Licenses

- **Ironoak Challenge Suite, scripts, and evaluation framework:** MIT License ([`LICENSE`](LICENSE)).
- **Batou Polyglot & Real-CVE Corpora (`corpora/batou/`):** MIT License, imported from [`turenlabs/batou`](https://github.com/turenlabs/batou) commit `080cfa8e` ([`corpora/batou/LICENSE.batou`](corpora/batou/LICENSE.batou)).
- **OWASP BenchmarkPython / BenchmarkJava (fetched externally):** GPL-3.0 / GPL-2.0, fetched at pinned commits from [`OWASP-Benchmark`](https://github.com/OWASP-Benchmark).
