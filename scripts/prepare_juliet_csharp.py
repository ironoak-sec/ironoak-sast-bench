#!/usr/bin/env python3
"""Deterministically split single-file NIST Juliet C# security test cases into pure TP (bad) and TN (good) files.

Standard Juliet C# files contain both `Bad()` and `Good()` inside `#if (!OMITBAD)` and `#if (!OMITGOOD)` blocks.
Splitting each file into standalone `*_bad.cs` and `*_good.cs` files eliminates file-level label contamination
so SARIF 2.1.0 SAST tools can be scored cleanly on TP vs. FP.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JULIET_SRC = ROOT / "corpora" / "external" / "juliet-csharp" / "src" / "testcases"
OUT_DIR = ROOT / "corpora" / "external" / "juliet-csharp-split"

TARGET_CWES: dict[str, tuple[str, str]] = {
    "CWE23_Relative_Path_Traversal": ("CWE-23", "pathtraver"),
    "CWE36_Absolute_Path_Traversal": ("CWE-36", "pathtraver"),
    "CWE78_OS_Command_Injection": ("CWE-78", "cmdi"),
    "CWE80_XSS": ("CWE-80", "xss"),
    "CWE89_SQL_Injection": ("CWE-89", "sqli"),
    "CWE90_LDAP_Injection": ("CWE-90", "ldapi"),
    "CWE94_Improper_Control_of_Generation_of_Code": ("CWE-94", "codei"),
    "CWE113_HTTP_Response_Splitting": ("CWE-113", "header"),
    "CWE134_Externally_Controlled_Format_String": ("CWE-134", "memory"),
    "CWE259_Hard_Coded_Password": ("CWE-259", "secrets"),
    "CWE321_Hard_Coded_Cryptographic_Key": ("CWE-321", "secrets"),
    "CWE327_Use_Broken_Crypto": ("CWE-327", "crypto"),
    "CWE328_Reversible_One_Way_Hash": ("CWE-328", "hash"),
    "CWE338_Weak_PRNG": ("CWE-338", "weakrand"),
    "CWE601_Open_Redirect": ("CWE-601", "redirect"),
    "CWE614_Sensitive_Cookie_Without_Secure": ("CWE-614", "securecookie"),
    "CWE643_Xpath_Injection": ("CWE-643", "xpathi"),
}

# Only standalone single-file flow variants (ending with _01.cs .. _45.cs, no a/b/c/base/Main)
SINGLE_FILE_RE = re.compile(r"_(0[1-9]|[1-3][0-9]|4[0-5])\.cs$")


def strip_block(src: str, omit_tag: str) -> str | None:
    """Remove `#if (!<omit_tag>) ... #endif` blocks and unwrap the surviving `#if (!<other>)` markers."""
    lines = src.splitlines()
    out: list[str] = []
    skip_depth = 0
    keep_depth = 0
    kept_any = False
    other_tag = "OMITBAD" if omit_tag == "OMITGOOD" else "OMITGOOD"

    for line in lines:
        s = line.strip()
        if s.startswith("#if") and omit_tag in s:
            skip_depth += 1
            continue
        if skip_depth > 0:
            if s.startswith("#if"):
                skip_depth += 1
            elif s.startswith("#endif"):
                skip_depth -= 1
            continue
        if s.startswith("#if") and other_tag in s:
            keep_depth += 1
            kept_any = True
            continue
        if keep_depth > 0 and s.startswith("#endif"):
            keep_depth -= 1
            continue
        out.append(line)

    if not kept_any or skip_depth != 0 or keep_depth != 0:
        return None
    return "\n".join(out) + "\n"


def main(max_pairs_per_cwe: int = 45) -> None:
    if not JULIET_SRC.is_dir():
        raise SystemExit(f"Juliet C# not found at {JULIET_SRC}. Run: python3 scripts/fetch_corpora.py --juliet")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    cases = []
    for cwe_dir_name, (cwe_id, fam) in sorted(TARGET_CWES.items()):
        cdir = JULIET_SRC / cwe_dir_name
        if not cdir.is_dir():
            continue
        candidates = sorted(
            p for p in cdir.rglob("*.cs")
            if SINGLE_FILE_RE.search(p.name) and "Program.cs" not in p.name
        )
        # Evenly stride across candidates so we sample diverse sources/sinks/flow variants
        if len(candidates) > max_pairs_per_cwe:
            step = len(candidates) / max_pairs_per_cwe
            selected = [candidates[int(i * step)] for i in range(max_pairs_per_cwe)]
        else:
            selected = candidates

        count_cwe = 0
        for p in selected:
            raw = p.read_text(encoding="utf-8", errors="replace")
            bad_src = strip_block(raw, "OMITGOOD")
            good_src = strip_block(raw, "OMITBAD")
            if not bad_src or not good_src:
                continue
            stem = p.stem
            sub = OUT_DIR / cwe_dir_name
            sub.mkdir(parents=True, exist_ok=True)

            bad_p = sub / f"{stem}_bad.cs"
            good_p = sub / f"{stem}_good.cs"
            bad_p.write_text(bad_src, encoding="utf-8")
            good_p.write_text(good_src, encoding="utf-8")

            bad_rel = bad_p.relative_to(ROOT).as_posix()
            good_rel = good_p.relative_to(ROOT).as_posix()
            cases.append({
                "id": f"juliet_csharp/{cwe_dir_name}/{stem}_bad",
                "language": "csharp",
                "tier": "juliet_nist",
                "expected_vulnerable": True,
                "cwe": cwe_id,
                "cwe_family": fam,
                "target_file": bad_rel,
                "files": [bad_rel],
                "description": f"NIST Juliet C# {cwe_id} Bad(): {stem}",
            })
            cases.append({
                "id": f"juliet_csharp/{cwe_dir_name}/{stem}_good",
                "language": "csharp",
                "tier": "juliet_nist",
                "expected_vulnerable": False,
                "cwe": cwe_id,
                "cwe_family": fam,
                "target_file": good_rel,
                "files": [good_rel],
                "description": f"NIST Juliet C# {cwe_id} Good(): {stem}",
            })
            count_cwe += 2
        print(f"  {cwe_dir_name:44s}: {count_cwe:4d} cases ({count_cwe//2} bad, {count_cwe//2} good)")

    manifest = {
        "schema_version": 1,
        "corpus": "juliet_csharp",
        "license": "Public-Domain",
        "total_cases": len(cases),
        "cases": cases,
    }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared {len(cases)} split Juliet C# cases in {OUT_DIR}")


if __name__ == "__main__":
    main()
