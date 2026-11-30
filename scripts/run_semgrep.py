#!/usr/bin/env python3
"""Reproducible Semgrep OSS baseline runner for ironoak-sast-bench."""

import argparse
import json
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_config(name: str, configs: list[str], targets: list[Path], out_json: Path) -> None:
    sarif_dir = ROOT / "results" / "raw_sarif"
    sarif_dir.mkdir(parents=True, exist_ok=True)
    sarif_path = sarif_dir / f"{name}.sarif"

    cmd = ["semgrep", "scan"]
    for cfg in configs:
        cmd.extend(["--config", cfg])
    cmd.extend([
        "--sarif",
        "--output",
        str(sarif_path),
        "--metrics=off",
        "--no-git-ignore",
        "--exclude",
        "manifest.json",
        "--quiet",
    ])
    cmd.extend(str(t) for t in targets if t.exists())

    ver = subprocess.check_output(["semgrep", "--version"], text=True).strip().splitlines()[0]
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, capture_output=True, text=True)
    elapsed = time.perf_counter() - t0
    if proc.returncode not in (0, 1):
        raise RuntimeError(f"semgrep failed (exit {proc.returncode}): {proc.stderr}")

    subprocess.run(
        [
            "python3",
            str(ROOT / "scripts" / "evaluate.py"),
            "--sarif",
            str(sarif_path),
            "--tool",
            f"Semgrep OSS {ver} ({'+'.join(configs)})",
            "--elapsed",
            f"{elapsed:.3f}",
            "--out",
            str(out_json),
        ],
        check=True,
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Run reproducible Semgrep OSS baselines.")
    ap.add_argument("--in-repo-only", action="store_true", help="Skip external OWASP corpora")
    args = ap.parse_args()

    targets = [
        ROOT / "corpora" / "ironoak_challenge",
        ROOT / "corpora" / "ironoak_polyglot",
        ROOT / "corpora" / "castle_c250" / "CASTLE-C250",
        ROOT / "corpora" / "batou",
    ]
    if not args.in_repo_only:
        owasp_py = ROOT / "corpora" / "external" / "owasp-benchmark-python" / "testcode"
        if owasp_py.exists():
            targets.append(owasp_py)
        owasp_java = (
            ROOT
            / "corpora"
            / "external"
            / "owasp-benchmark-java"
            / "src"
            / "main"
            / "java"
            / "org"
            / "owasp"
            / "benchmark"
            / "testcode"
        )
        if owasp_java.exists():
            targets.append(owasp_java)
        bp_standalone = ROOT / "corpora" / "external" / "benchproctor" / "Benchmarks" / "standalone"
        if bp_standalone.exists():
            for lang in ["bash", "c", "cpp", "go", "java", "javascript", "php", "python", "rust", "typescript"]:
                ld = bp_standalone / lang
                if ld.exists():
                    targets.append(ld)
        juliet_cs = ROOT / "corpora" / "external" / "juliet-csharp-split"
        if juliet_cs.exists():
            targets.append(juliet_cs)
        prepared_dir = ROOT / "corpora" / "external" / "prepared"
        if prepared_dir.exists():
            targets.append(prepared_dir)

    run_config("semgrep_default", ["p/default"], targets, ROOT / "results" / "semgrep_default.json")
    run_config(
        "semgrep_security_audit",
        ["p/security-audit", "p/owasp-top-ten", "p/cwe-top-25"],
        targets,
        ROOT / "results" / "semgrep_security_audit.json",
    )


if __name__ == "__main__":
    main()
