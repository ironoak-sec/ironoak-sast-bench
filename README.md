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

## Day-1 Empirical Baseline: Semgrep OSS 1.165.0

Before writing a single line of `ironoak-sast`, we ran **Semgrep OSS 1.165.0** under two standard rule configurations across all **2,362 cases** and scored its SARIF 2.1.0 output with [`scripts/evaluate.py`](scripts/evaluate.py).

![OWASP-Style Accuracy Quadrant](charts/owasp_roc_quadrant.svg)

### Track-Level Baseline Scorecard (Strict CWE-Aware Scoring)

| Track | Cases | Semgrep `p/default` (TPR / FPR / F1 / **Youden J**) | Semgrep `security-audit+owasp+cwe25` (TPR / FPR / F1 / **Youden J**) |
| :--- | ---: | :--- | :--- |
| **Overall (All 4 Tracks)** | **2,362** | 26.5% / 10.9% / 37.7% / **+15.7%** | 26.2% / 9.9% / 37.7% / **+16.3%** |
| **OWASP BenchmarkPython** | 1,230 | 23.0% / 9.0% / 33.2% / **+14.0%** | 27.7% / 9.5% / 38.4% / **+18.1%** |
| **Batou Polyglot Bench** | 996 | 26.9% / 12.4% / 38.6% / **+14.5%** | 23.1% / 9.8% / 34.7% / **+13.2%** |
| **Batou Real CVEs** | 94 | 44.7% / 21.3% / 53.8% / **+23.4%** | 42.5% / 14.9% / 54.0% / **+27.7%** |
| **Ironoak Challenge Suite** | 42 | 52.4% / 19.1% / 61.1% / **+33.3%** | 33.3% / 14.3% / 45.2% / **+19.1%** |
| **Wall-Clock Scan Time** | 2,386 files (2.67 MB) | **8.55 s** (`278.9 files/s`, `0.31 MB/s`) | **7.66 s** (`311.6 files/s`, `0.35 MB/s`) |

*(For reference, Ironoak's `ironoak-ir` parses and builds full Semantic IR + 4,601 CFGs across the entire 3,712-file / 5.20 MB `corpora/` tree in **1.21 s** — `4.31 MB/s`, >12× faster than Semgrep's scan rate.)*

---

## Where Legacy SAST Struggles (Challenge Tier Breakdown)

![Semgrep OSS Challenge Tier Breakdown](charts/semgrep_challenge_gaps.svg)

| Challenge Tier | Cases | Semgrep `p/default` TPR | Semgrep `p/default` FPR | Youden J | Architectural Root Cause |
| :--- | :---: | ---: | ---: | ---: | :--- |
| **`secondary_parse_sink`** | 10 | **20.0%** | 0.0% | **+20.0%** | Hardcoded YAML sink lists miss custom internal DB/shell/HTML wrappers (`acme_wire.dispatch_frame`, `corpBus.Invoke`, `mountFragment`, `raw_sql_bridge`). |
| **`cfg_allowlist_guard`** | 6 | 66.7% | **66.7%** | **0.0%** | Without path-sensitive CFG dominance analysis, a sound `if x not in (...) { return }` guard looks identical to a buggy guard that logs and falls through. |
| **`bitmask_sanitizer`** | 8 | 75.0% | **50.0%** | **+25.0%** | Boolean taint and pattern rules misfire on type-narrowing casts (`int()`, `intval()`, `parseInt()`) or fail to distinguish XSS vs. SQLi vs. Path Traversal sanitizers. |
| **`cross_file_wrapper`** | 12 | **50.0%** | 0.0% | **+50.0%** | Single-file OSS analysis misses multi-hop cross-module source→service→sink wrapper chains without compositional function summaries. |
| **`polyglot_infra_cli`** | 6 | 66.7% | 0.0% | **+66.7%** | Mixed C#, Bash `eval`, and Terraform/HCL misconfiguration coverage varies widely across rule packs. |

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
