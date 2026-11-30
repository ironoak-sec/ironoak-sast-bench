# Ironoak SAST Benchmark Suite (`ironoak-sast-bench`)

> **A reproducible, SARIF 2.1.0–native polyglot security benchmark spanning ALL 23 Ironoak languages + AWS CDK v2 — 35,836 zero-clone TP/FP cases (34,746 strictly independent) evaluated head-to-head across 26 open-source engines as the foundation for [Ironoak SAST](https://github.com/ironoak-sec).**

> **True out-of-the-box open-source defaults & clean domain separation:** Every engine is evaluated strictly on its **stock, un-tuned default open-source ruleset** — no custom benchmark rules, no paid Pro tiers (e.g., Semgrep Pro inter-file engine), no third-party framework stub plugins (e.g., Psalm Laravel/Symfony plugins), and no opt-in noisy regex-spray modes (`batou --with-regex` is excluded from default rankings because it fires on 57%–81% of safe controls, e.g. 720/720 FastAPI & NestJS files, gaming Strict-CWE Youden's J via off-target alerts). Application SAST, Infrastructure-as-Code / Containers (**paired-differential scoring** to eliminate background-rule collisions on minimal KICS negative fixtures), and SCA / Embedded Payload modes are scored and ranked in **3 separate tiers** so tools are compared strictly apples-to-apples within their domain.

![Per-Language & Per-Tier Security Engine Ranking](charts/per_language_ranking.svg)

Every Ironoak language carries **120 to 4,200 strictly unique, parser/compiler-verified TP/TN security cases** (zero template clones), scored on strictly independent tracks (excluding Batou's own suites from per-language and aggregate comparisons; self-authored `ironoak_*` tracks are explicitly tagged in `SELF_AUTHORED_TRACKS` so Ironoak SAST will be isolated the same way once evaluated).

![Corpus Coverage Overview](charts/corpus_overview.svg)

---

## 3-Tier Multi-Tool Accuracy Quadrants (23 Languages + AWS CDK · 26 Engines)

Each quadrant compares every applicable engine **apples-to-apples on strictly independent cases within its tier** (`CodeQL Kotlin 140/140` and `CodeQL Swift 120/120` are compiled 100% via compile-time API stubs so CodeQL is never penalized for missing external build dependencies).

![Per-Language & IaC Multi-Tool Accuracy Quadrants](charts/per_language_quadrants.svg)

### Tier 1 — Application SAST (14 Languages · Strict-CWE Youden's J · Any-Alert `rFPR`)

| Language | Indep. Cases | #1 Default (`rFPR`) | OpenGrep `2.1` | Semgrep `p/def` | Batou `def` | CodeQL `2.27` | Bearer `2.1` | Specialist Engines |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`java`** | 4,182 | **CodeQL +48.0%** *(57.6%)* | +37.0% | +33.7% | +41.2% | **+48.0%** | +29.3% | PMD 0.0% |
| **`go`** | 1,220 | **Batou +34.3%** *(22.8%)* | +23.9% | +23.9% | **+34.3%** | +18.7% | +19.0% | Gosec +18.0% |
| **`python`** | 3,438 | **Ruff +25.3%** *(17.9%)* | +16.1% | +13.4% | +23.5% | +8.8% | +20.8% | **Ruff +25.3%** *(0.87s)*, Bandit +24.2% |
| **`swift`** | 120 | **Batou +21.7%** *(16.7%)* | +10.0% | +3.3% | **+21.7%** | +3.3% *(120/120)* | — | Gitleaks +3.3% |
| **`javascript`** | 1,440 | **CodeQL +17.4%** *(11.7%)* | +6.4% | +5.0% | +8.3% | **+17.4%** | +5.4% | ESLint +0.6% |
| **`typescript`** | 1,522 | **CodeQL +17.3%** *(13.3%)* | +6.7% | +5.3% | +3.5% | **+17.3%** | +6.4% | ESLint +0.8% |
| **`c`** | 1,392 | **Cppcheck +14.0%** *(0.0%)* | +3.9% | 0.0% | +7.0% | +3.1% | — | **Cppcheck +14.0%**, Clang SA +12.6%, Flawfinder +1.9% |
| **`php`** | 1,444 | **Batou +13.3%** *(16.5%)* | +6.1% | +2.5% | **+13.3%** | — | +2.2% | Psalm +0.3% *(+100% Challenge / +66.7% CVEs)* |
| **`kotlin`** | 140 | **Batou +12.9%** *(10.0%)* | +10.0% | +7.1% | **+12.9%** | +10.0% *(140/140)* | — | Gitleaks +2.9%, Detekt 0.0% *(100% style rFPR)* |
| **`cpp`** | 2,112 | **Cppcheck +12.2%** *(4.1%)* | 0.0% | 0.0% | +5.8% | +3.2% | — | **Cppcheck +12.2%**, Clang SA +9.2%, Flawfinder +4.8% |
| **`ruby`** | 1,360 | **CodeQL +10.0%** *(29.0%)* | +6.2% | +7.6% | +2.2% | **+10.0%** | +1.8% | Brakeman +6.3% *(9.3% rFPR)*, RuboCop Sec +2.1% |
| **`csharp`** | 1,328 | **CodeQL +8.6%** *(1.4%)* | +0.1% | +0.1% | +3.8% | **+8.6%** | — | — |
| **`rust`** | 1,206 | **Batou +8.3%** *(23.1%)* | +4.6% | 0.0% | **+8.3%** | +4.3% | — | — |
| **`bash`** | 458 | **ShellCheck +2.2%** *(35.8%)* | 0.0% | 0.0% | +0.9% | — | — | **ShellCheck +2.2%** *(+9.6% relaxed)* |

### Tier 2 — Infrastructure-as-Code & Containers (5 Targets · Paired-Differential `diffJ` · `regFPR`)

> **Why paired-differential scoring (`R(P) \ R(N)`)?** Upstream KICS negative fixtures fix only the single misconfiguration under test while leaving unrelated baseline flags (e.g., missing `HEALTHCHECK`) in both positive and negative files. Paired-differential scoring credits rules that specifically detect the vulnerable property removed in the paired fix and penalizes rules that regress on the fixed control (`regFPR`).

| IaC Target | Indep. Cases | #1 Default (`regFPR`) | Checkov `3.4` | Trivy `config` | OpenGrep `2.1` | Semgrep `p/def` | Specialist IaC Scanners |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- |
| **`dockerfile`** | 290 | **Trivy +37.2%** *(17.2%)* | +23.4% | **+37.2%** | +8.3% | -6.2% | Hadolint +33.8% *(35.2% regFPR)* |
| **`hcl`** *(Terraform)* | 2,280 | **Checkov +32.5%** *(15.8%)* | **+32.5%** | +16.8% | +15.9% | +11.6% | — |
| **`json`** *(CFN/ARM/K8s)* | 1,878 | **Checkov +16.2%** *(14.0%)* | **+16.2%** | +10.5% | +1.2% | +1.1% | cfn-lint -0.3% |
| **`yaml`** *(CFN/K8s/CI)* | 2,864 | **Checkov +14.9%** *(8.9%)* | **+14.9%** | +13.5% | +3.2% | +3.3% | Kubescape +2.2%, KubeLinter +1.6%, cfn-lint -0.3% |
| **`aws_cdk`** *(TS+Py v2)* | 100 | **OpenGrep +4.0%** *(0.0%)* | 0.0% | 0.0% | **+4.0%** *(secrets only)* | 0.0% | Bearer +2.0% *(0/46 CDK v2 infra rules caught statically)* |

### Tier 3 — SCA, Embedded & Specialized Payload Modes (5 Modes)

| Mode | Indep. Cases | Category | #1 Default (`FPR`) | Engines |
| :--- | ---: | :--- | :--- | :--- |
| **`toml`** *(RustSec)* | 1,420 | **Cargo SCA** | **OSV-Scanner +65.5%** *(32.5%)* | **OSV-Scanner 2.7 +65.5%** *(98.0% TPR)*, **Trivy `fs` SCA +52.8%** *(0.55s)*; SAST tools 0.0% |
| **`html`** *(DOMPurify)* | 1,238 | **Browser XSS Payloads** | **OpenGrep +1.0%** *(0.8%)* | OpenGrep +1.0%, Semgrep +0.2% |
| **`asm`** *(GAS x86_64)* | 1,170 | **Compiled Assembly** | **OpenGrep +0.2%** *(0.0%)* | OpenGrep +0.2%, Gitleaks +0.2% |
| **`php_only`** *(SARD)* | 1,424 | **Tagless PHP Mode** | *None > 0%* | Embedded snippet mode without `<?php` (standard PHP SAST requires `<?php`) |
| **`sql`** *(libinjection)* | 820 | **Raw SQLi Payloads** | *None > 0%* | Raw SQL payload corpus (WAF / secondary-parse sink target) |

---

## 3-Tier Blind-Spot Matrix (23 Languages + AWS CDK × 26 Engines)

![3-Tier Blind-Spot Matrix](charts/language_blindspot_matrix.svg)

---

## Generalization Across Independent Tracks

![Generalization Across 11 Strictly Independent Tracks](charts/semgrep_challenge_gaps.svg)

### Benchmark Tracks (22 Tracks · 35,836 Cases)

| Track | Scope | Source & License | Cases (Vuln / Safe) | Languages |
| :--- | :---: | :--- | :---: | :--- |
| **`benchproctor`** | Independent | [`TheAuditorTool/BenchProctor`](https://github.com/TheAuditorTool/BenchProctor) `@0887c7d1` (Apache-2.0) | **15,372** (7,686 / 7,686) | 11 langs · 25 frameworks (Spring, Jakarta, Django, FastAPI, Flask, Express, Koa, NestJS, Gin, `net/http`, Axum, Actix, Laravel, Symfony, Rails, Sinatra, C++ `httplib`, C, Bash) |
| **`kics_yaml`** | Independent | [`Checkmarx/kics`](https://github.com/Checkmarx/kics) `@39fc33be` (Apache-2.0) | **2,864** (1,432 / 1,432) | YAML (954 CloudFormation, OpenAPI, Ansible, K8s, Docker Compose, GCP, Pulumi & CI/CD queries) |
| **`owasp_java`** | Independent | [`OWASP-Benchmark/BenchmarkJava`](https://github.com/OWASP-Benchmark/BenchmarkJava) `@10dfcc54` (GPL-2.0) | **2,740** (1,415 / 1,325) | Java (11 CWE categories) |
| **`kics_hcl`** | Independent | [`Checkmarx/kics`](https://github.com/Checkmarx/kics) `@39fc33be` (Apache-2.0) | **2,254** (1,127 / 1,127) | Terraform HCL (763 AWS/Azure/GCP/K8s queries) |
| **`kics_json`** | Independent | [`Checkmarx/kics`](https://github.com/Checkmarx/kics) `@39fc33be` (Apache-2.0) | **1,858** (929 / 929) | JSON (519 CloudFormation/OpenAPI/ARM/K8s queries) |
| **`juliet_php_only`** | Independent | [`NIST SARD PHP`](https://github.com/snyk-schmidtty/juliet-php) `@6c8ea181` (Public Domain) | **1,400** (700 / 700) | Tagless `php_only` across 8 CWEs |
| **`rustsec_toml`** | Independent | [`rustsec/advisory-db`](https://github.com/rustsec/advisory-db) `@05e4504a` (CC0-1.0) | **1,400** (700 / 700) | Vulnerable vs. patched `Cargo.toml` (`CWE-1104`) |
| **`juliet_csharp`** | Independent | [`NIST Juliet C#`](https://github.com/snyk-schmidtty/juliet-test-suite-csharp) `@adf33141` (Public Domain) | **1,326** (663 / 663) | Split pure `*_bad.cs` / `*_good.cs` (17 CWEs) |
| **`owasp_python`** | Independent | [`OWASP-Benchmark/BenchmarkPython`](https://github.com/OWASP-Benchmark/BenchmarkPython) `@f1291485` (GPL-3.0) | **1,230** (452 / 778) | Python |
| **`dompurify_html`** | Independent | [`cure53/DOMPurify`](https://github.com/cure53/DOMPurify) `@f8bd12e1` + [`libinjection`](https://github.com/client9/libinjection) `@e86ff401` | **1,218** (609 / 609) | Real browser XSS/mXSS vs. sanitized HTML (`CWE-79`) |
| **`compiled_asm`** | Independent | `clang -S -O0` x86_64 GAS from `CASTLE-C250` + `BenchProctor C` | **1,146** (605 / 541) | Real compiler-emitted `.S` assembly |
| **`libinjection_sql`** | Independent | [`client9/libinjection`](https://github.com/client9/libinjection) `@e86ff401` (BSD-3-Clause) | **800** (400 / 400) | Real SQLi payloads vs. escaped `false_positives.txt` |
| **`kics_dockerfile`** | Independent | [`Checkmarx/kics`](https://github.com/Checkmarx/kics) `@39fc33be` (Apache-2.0) | **266** (133 / 133) | Dockerfile (48 queries across 16 CWEs) |
| **`castle_c250`** | Independent | [`CASTLE-Benchmark`](https://github.com/CASTLE-Benchmark/CASTLE-Benchmark) `@c7391c9e` (MIT, vendored) | **250** (150 / 100) | Academic C across 25 CWEs |
| **`ironoak_polyglot`** | Authored* | [`scripts/build_polyglot_corpus.py`](scripts/build_polyglot_corpus.py) (MIT, in-repo) | **196** (98 / 98) | 100%-unique 10-language polyglot suite |
| **`ironoak_kotlin`** | Authored* | [`scripts/build_kotlin_corpus.py`](scripts/build_kotlin_corpus.py) (MIT, in-repo) | **140** (70 / 70) | 100%-unique Ktor, Spring Boot, Android & JVM Kotlin (`kotlinc` + Ironoak verified) |
| **`ironoak_swift`** | Authored* | [`scripts/build_swift_corpus.py`](scripts/build_swift_corpus.py) (MIT, in-repo) | **120** (60 / 60) | 100%-unique Vapor, iOS/UIKit, Foundation & CryptoKit Swift (`swiftc` + Ironoak verified) |
| **`ironoak_aws_cdk`** | Authored* | [`scripts/build_aws_cdk_corpus.py`](scripts/build_aws_cdk_corpus.py) (MIT, in-repo) | **100** (50 / 50) | 100%-unique programmatic AWS CDK v2 IaC (60 TypeScript `aws-cdk-lib` + 40 Python `aws_cdk`) |
| **`ironoak_challenge`** | Authored* | Original hard multi-file suite (MIT, in-repo) | **42** (21 / 21) | Cross-file wrappers, secondary-parse sinks, sanitizer traps |
| **`ironoak_dockerfile`** | Authored* | [`scripts/build_dockerfile_corpus.py`](scripts/build_dockerfile_corpus.py) (MIT, in-repo) | **24** (12 / 12) | 100%-unique container secrets, TLS bypass, `curl\|sh`, sudo/chmod |
| **`batou_bench`** | *In-sample* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **996** (498 / 498) | C, C++, C#, Go, JS, PHP, Rust *(excl. from indep.)* |
| **`batou_cve`** | *In-sample* | [`turenlabs/batou`](https://github.com/turenlabs/batou) `@080cfa8e` (MIT, vendored) | **94** (47 / 47) | Go, Java, JS, PHP, Python CVEs *(excl. from indep.)* |

*\*`Authored` tracks are independent of all 26 currently benchmarked third-party engines; once Ironoak SAST is built, `SELF_AUTHORED_TRACKS` in `scripts/evaluate.py` isolates them identically to `batou_*`.*

---

## Quickstart

```bash
git clone https://github.com/ironoak-sec/ironoak-sast-bench.git
cd ironoak-sast-bench

# 1. Fetch pinned upstream corpora (materialized in gitignored corpora/external/)
python3 scripts/fetch_corpora.py --all-external
python3 scripts/prepare_juliet_csharp.py
python3 scripts/prepare_upstream_suites.py

# 2. Inspect exact stock commands for all 26 engines & evaluate any SARIF 2.1.0 report
python3 scripts/run_benchmarks.py --list
python3 scripts/evaluate.py --summary
python3 scripts/evaluate.py --sarif path/to/output.sarif --tool "MySAST v1.0" --out results/my_sast.json

# 3. Regenerate 3-tier SVG charts
python3 scripts/generate_charts.py
```

---

## Licenses & Attribution

- **Benchmark harness, Ironoak suites & charts:** MIT ([`LICENSE`](LICENSE)).
- **Vendored MIT tracks:** [`CASTLE-C250`](corpora/castle_c250/LICENSE.castle), [`turenlabs/batou`](corpora/batou/LICENSE.batou).
- **Externally fetched upstream tracks (pinned in [`corpora/sources.json`](corpora/sources.json)):** BenchProctor (Apache-2.0), Checkmarx KICS (Apache-2.0), RustSec Advisory DB (CC0-1.0), DOMPurify (Apache-2.0/MPL-2.0), libinjection (BSD-3-Clause), OWASP BenchmarkJava/Python (GPL-2.0/GPL-3.0), NIST Juliet C# & SARD PHP (Public Domain).
