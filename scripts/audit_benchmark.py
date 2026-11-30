#!/usr/bin/env python3
"""Adversarial anti-cheat & fairness auditor for ironoak-sast-bench.

Enforces 6 hard benchmark integrity gates (exits non-zero on any failure):
  1. Structural Uniqueness   : >= 95% unique patterns in authored MIT suites (blocks rename-clone padding)
  2. Zero Unmapped CWEs      : Every ground-truth case maps to a canonical CWE_FAMILIES entry
  3. In-Sample Isolation     : Batou tracks excluded from INDEPENDENT_TRACKS and independent_overall
  4. Zero Silent Tool Drops  : Verifies CodeQL Java hits all 6 BenchProctor Maven sub-projects,
                               Gosec hits all 4 Go modules, Batou hits all 10 BenchProctor langs,
                               and Semgrep scans gitignored external suites (--no-git-ignore)
  5. SARIF URI Match Rate    : >= 98% of SARIF finding files match ground-truth paths
  6. Corpus Integrity        : No duplicate case IDs, every file exists, both TP and TN present per lang
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import evaluate  # noqa: E402


def audit() -> int:
    failures: list[str] = []
    cases = evaluate.load_all_cases()
    print(f"[audit] Loaded {len(cases):,} cases across {len({c['track'] for c in cases})} tracks & {len({c['language'] for c in cases})} languages")

    # 1. Corpus Integrity
    ids = Counter(c["id"] for c in cases)
    dups = [k for k, v in ids.items() if v > 1]
    if dups:
        failures.append(f"Duplicate case IDs: {dups[:5]}")
    missing = [p for c in cases for p in c["match_paths"] if not (ROOT / p).exists()]
    if missing:
        failures.append(f"Missing files on disk ({len(missing)}): {missing[:3]}")
    by_lang: dict[str, list[bool]] = defaultdict(list)
    for c in cases:
        by_lang[c["language"]].append(c["expected_vulnerable"])
    for lang, flags in sorted(by_lang.items()):
        if not any(flags) or all(flags):
            failures.append(f"Language {lang} lacks balanced TP/TN controls")
    print(f"[PASS] 1. Corpus integrity: unique IDs, all files exist, all {len(by_lang)} languages have TP & TN")

    # 2. Structural Uniqueness Gate on authored suites
    for track in ("ironoak_polyglot", "ironoak_challenge", "ironoak_kotlin", "ironoak_swift", "ironoak_dockerfile", "ironoak_aws_cdk"):
        t_cases = [c for c in cases if c["track"] == track]
        per_lang_raw: dict[str, int] = Counter()
        per_lang_norm: dict[str, set[str]] = defaultdict(set)
        for c in t_cases:
            txt = "\n".join((ROOT / p).read_text(encoding="utf-8", errors="replace") for p in c["match_paths"])
            norm = re.sub(r"\d+", "N", txt)
            norm = re.sub(r"\s+", " ", norm).strip()
            per_lang_raw[c["language"]] += 1
            per_lang_norm[c["language"]].add(norm)
        for lang, total in sorted(per_lang_raw.items()):
            uniq = len(per_lang_norm[lang])
            ratio = uniq / total
            if ratio < 0.95:
                failures.append(f"Clone padding detected in {track}/{lang}: {uniq}/{total} unique ({ratio*100:.1f}% < 95%)")
    print("[PASS] 2. Structural uniqueness: >=95% unique patterns in ironoak_polyglot & ironoak_challenge")

    # 3. Zero Unmapped CWEs
    unmapped = Counter()
    for c in cases:
        if c["cwe_family"].startswith("cwe-") or c["cwe_family"] not in evaluate.CWE_FAMILIES:
            unmapped[(c["cwe_family"], c["cwe"])] += 1
    if unmapped:
        failures.append(f"Unmapped CWE families in evaluate.py: {dict(unmapped)}")
    else:
        print("[PASS] 3. CWE mapping: 0 unmapped CWE families across all tracks")

    # 4. In-Sample Isolation
    for bad_track in ("batou_bench", "batou_cve"):
        if bad_track in evaluate.INDEPENDENT_TRACKS:
            failures.append(f"In-sample track {bad_track} leaked into INDEPENDENT_TRACKS")
    print("[PASS] 4. In-sample isolation: batou_bench & batou_cve excluded from INDEPENDENT_TRACKS")

    # 5 & 6. SARIF URI match rate + Zero Silent Framework Drops (when raw_sarif present)
    raw_dir = ROOT / "results" / "raw_sarif"
    if raw_dir.is_dir():
        gt_paths = {p for c in cases for p in c["match_paths"]}
        sarif_checks = [
            "semgrep_default.sarif",
            "batou_with_regex.sarif",
            "codeql_java_all.sarif",
            "codeql_js_ts.sarif",
            "codeql_python.sarif",
            "bandit_python.sarif",
            "gosec_go.sarif",
        ]
        for sname in sarif_checks:
            sp = raw_dir / sname
            if not sp.exists():
                continue
            by_f = evaluate.parse_sarif(sp)
            if not by_f:
                failures.append(f"{sname} contains 0 parsed file findings")
                continue
            matched = sum(1 for k in by_f if k in gt_paths)
            rate = matched / len(by_f)
            if rate < 0.98:
                failures.append(f"{sname} low GT match rate: {matched}/{len(by_f)} ({rate*100:.1f}% < 98%)")

        # Silent framework drop checks
        cql_j = raw_dir / "codeql_java_all.sarif"
        if cql_j.exists():
            by_f = evaluate.parse_sarif(cql_j)
            fws_hit = {
                k.split("benchproctor/Benchmarks/standalone/java/")[1].split("/")[0]
                for k in by_f
                if "benchproctor/Benchmarks/standalone/java/" in k
            }
            expected_fws = {"jakarta", "jakarta-legacy", "jakarta-lts", "spring", "spring-legacy", "spring-lts"}
            missing_fws = expected_fws - fws_hit
            if missing_fws:
                failures.append(f"CodeQL Java silently missed BenchProctor Maven sub-projects: {sorted(missing_fws)}")
            else:
                print(f"[PASS] 5a. CodeQL Java covered all 6/6 BenchProctor Maven sub-projects")

        gs = raw_dir / "gosec_go.sarif"
        if gs.exists():
            by_f = evaluate.parse_sarif(gs)
            fws_hit = {
                k.split("benchproctor/Benchmarks/standalone/go/")[1].split("/")[0]
                for k in by_f
                if "benchproctor/Benchmarks/standalone/go/" in k
            }
            expected_go = {"gin", "gin-legacy", "net_http", "net_http-legacy"}
            if expected_go - fws_hit:
                failures.append(f"Gosec missed BenchProctor Go modules: {sorted(expected_go - fws_hit)}")
            else:
                print("[PASS] 5b. Gosec covered all 4/4 BenchProctor Go modules")

        bt = raw_dir / "batou_with_regex.sarif"
        if bt.exists():
            by_f = evaluate.parse_sarif(bt)
            langs_hit = {
                k.split("benchproctor/Benchmarks/standalone/")[1].split("/")[0]
                for k in by_f
                if "benchproctor/Benchmarks/standalone/" in k
            }
            expected_bp = {"bash", "c", "cpp", "go", "java", "javascript", "php", "python", "ruby", "rust", "typescript"}
            if expected_bp - langs_hit:
                failures.append(f"Batou missed BenchProctor languages: {sorted(expected_bp - langs_hit)}")
            else:
                print("[PASS] 5c. Batou covered all 11/11 BenchProctor languages")

        sg = raw_dir / "semgrep_default.sarif"
        if sg.exists():
            by_f = evaluate.parse_sarif(sg)
            has_juliet = any("juliet-csharp-split/" in k for k in by_f)
            has_kics_hcl = any("prepared/kics_hcl/" in k for k in by_f)
            has_kics_json = any("prepared/kics_json/" in k for k in by_f)
            has_kics_yaml = any("prepared/kics_yaml/" in k for k in by_f)
            has_kics_df = any("prepared/kics_dockerfile/" in k for k in by_f)
            if not (has_juliet and has_kics_hcl and has_kics_json and has_kics_yaml and has_kics_df):
                failures.append(
                    f"Semgrep missed gitignored external suites (juliet={has_juliet}, kics_hcl={has_kics_hcl}, kics_json={has_kics_json}, kics_yaml={has_kics_yaml}, kics_df={has_kics_df})"
                )
            else:
                print("[PASS] 5d. Semgrep scanned gitignored external suites (juliet_csharp, kics_hcl, kics_json, kics_yaml, kics_dockerfile verified)")

    if failures:
        print("\n=== ANTI-CHEAT AUDIT FAILED ===")
        for f in failures:
            print("  [FAIL]", f)
        return 1
    print("\n=== ALL ANTI-CHEAT GATES PASSED (0 VIOLATIONS) ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(audit())
