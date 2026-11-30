#!/usr/bin/env python3
"""Deterministic fetcher for pinned external SAST corpora (OWASP BenchmarkPython, BenchmarkJava, Batou)."""

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_FILE = ROOT / "corpora" / "sources.json"


def run(cmd: list[str], cwd: Path | None = None) -> None:
    subprocess.run(cmd, cwd=cwd, check=True)


def clone_pinned(repo: str, commit: str, dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)
    run(["git", "init", "-q"], cwd=dest)
    run(["git", "remote", "add", "origin", repo], cwd=dest)
    run(["git", "fetch", "--depth", "1", "origin", commit], cwd=dest)
    run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=dest)


def import_batou(src_meta: dict) -> None:
    dest = ROOT / src_meta["path"]
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp) / "batou"
        clone_pinned(src_meta["repository"], src_meta["commit"], tmp_path)

        # Copy MIT LICENSE for full upstream attribution
        lic = tmp_path / "LICENSE"
        if lic.exists():
            shutil.copy2(lic, dest / "LICENSE.batou")

        # Copy Ironoak-supported language suites from testdata/bench
        ironoak_bench_langs = ["c", "cpp", "csharp", "go", "javascript", "php", "rust"]
        bench_dst = dest / "bench"
        bench_dst.mkdir(parents=True, exist_ok=True)
        for lang in ironoak_bench_langs:
            src_dir = tmp_path / "testdata" / "bench" / lang
            if src_dir.is_dir():
                shutil.copytree(src_dir, bench_dst / lang)

        # Copy all real-world CVE benches for Ironoak-supported languages
        cve_suites = ["gocve-bench", "javacve-bench", "jscve-bench", "phpcve-bench", "pycve-bench"]
        cve_dst = dest / "cve"
        cve_dst.mkdir(parents=True, exist_ok=True)
        for suite in cve_suites:
            src_dir = tmp_path / "testdata" / suite
            if src_dir.is_dir():
                shutil.copytree(src_dir, cve_dst / suite)

    print(f"Imported Batou testdata ({src_meta['commit'][:8]}) into {dest}")


def fetch_external(src_meta: dict) -> None:
    dest = ROOT / src_meta["path"]
    if dest.exists() and (dest / ".git").exists():
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=dest, text=True).strip()
        if head == src_meta["commit"]:
            print(f"Already up to date: {src_meta['id']} ({head[:8]})")
            return
    clone_pinned(src_meta["repository"], src_meta["commit"], dest)
    print(f"Fetched {src_meta['id']} ({src_meta['commit'][:8]}) into {dest}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch pinned SAST benchmark corpora.")
    ap.add_argument("--batou", action="store_true", help="Refresh vendored MIT Batou testdata")
    ap.add_argument("--owasp-python", action="store_true", help="Fetch OWASP BenchmarkPython (GPL-3.0, gitignored)")
    ap.add_argument("--owasp-java", action="store_true", help="Fetch OWASP BenchmarkJava (GPL-2.0, gitignored)")
    ap.add_argument("--all-external", action="store_true", help="Fetch both OWASP BenchmarkPython and BenchmarkJava")
    args = ap.parse_args()

    sources = {s["id"]: s for s in json.loads(SOURCES_FILE.read_text())["sources"]}

    if not any([args.batou, args.owasp_python, args.owasp_java, args.all_external]):
        args.owasp_python = True

    if args.batou:
        import_batou(sources["batou-testdata"])
    if args.owasp_python or args.all_external:
        fetch_external(sources["owasp-benchmark-python"])
    if args.owasp_java or args.all_external:
        fetch_external(sources["owasp-benchmark-java"])


if __name__ == "__main__":
    main()
