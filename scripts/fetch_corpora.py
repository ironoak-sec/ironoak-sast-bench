#!/usr/bin/env python3
"""Deterministic fetcher for pinned SAST benchmark corpora (OWASP, CASTLE, Batou, NIST Juliet)."""

from __future__ import annotations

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


def clone_pinned(repo: str, commit: str, dest: Path, sparse_paths: list[str] | None = None) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)
    run(["git", "init", "-q"], cwd=dest)
    run(["git", "remote", "add", "origin", repo], cwd=dest)
    if sparse_paths:
        run(["git", "config", "core.sparseCheckout", "true"], cwd=dest)
        run(["git", "sparse-checkout", "set", *sparse_paths], cwd=dest)
        run(["git", "fetch", "--depth", "1", "--filter=blob:none", "origin", commit], cwd=dest)
    else:
        run(["git", "fetch", "--depth", "1", "origin", commit], cwd=dest)
    run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=dest)


def import_castle(src_meta: dict) -> None:
    dest = ROOT / src_meta["path"]
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_p = Path(tmp) / "castle"
        clone_pinned(src_meta["repository"], src_meta["commit"], tmp_p)
        if (tmp_p / "LICENSE").exists():
            shutil.copy2(tmp_p / "LICENSE", dest / "LICENSE.castle")
        shutil.copy2(tmp_p / "datasets" / "CASTLE-C250.json", dest / "CASTLE-C250.json")
        shutil.copytree(tmp_p / "datasets" / "CASTLE-C250", dest / "CASTLE-C250")
    print(f"Imported CASTLE-C250 ({src_meta['commit'][:8]}) into {dest}")


def import_batou(src_meta: dict) -> None:
    dest = ROOT / src_meta["path"]
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp) / "batou"
        clone_pinned(src_meta["repository"], src_meta["commit"], tmp_path)
        if (tmp_path / "LICENSE").exists():
            shutil.copy2(tmp_path / "LICENSE", dest / "LICENSE.batou")
        bench_dst = dest / "bench"
        bench_dst.mkdir(parents=True, exist_ok=True)
        for lang in ["c", "cpp", "csharp", "go", "javascript", "php", "rust"]:
            src_dir = tmp_path / "testdata" / "bench" / lang
            if src_dir.is_dir():
                shutil.copytree(src_dir, bench_dst / lang)
        cve_dst = dest / "cve"
        cve_dst.mkdir(parents=True, exist_ok=True)
        for suite in ["gocve-bench", "javacve-bench", "jscve-bench", "phpcve-bench", "pycve-bench"]:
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
    clone_pinned(src_meta["repository"], src_meta["commit"], dest, src_meta.get("sparse_paths"))
    print(f"Fetched {src_meta['id']} ({src_meta['commit'][:8]}) into {dest}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch pinned SAST benchmark corpora.")
    ap.add_argument("--castle", action="store_true", help="Refresh vendored MIT CASTLE-C250")
    ap.add_argument("--batou", action="store_true", help="Refresh vendored MIT Batou testdata")
    ap.add_argument("--benchproctor", action="store_true", help="Fetch BenchProctor 2026.11.22.1 (14,012 cases across 10 langs)")
    ap.add_argument("--owasp-python", action="store_true", help="Fetch OWASP BenchmarkPython (1,230 cases)")
    ap.add_argument("--owasp-java", action="store_true", help="Fetch OWASP BenchmarkJava (2,740 cases)")
    ap.add_argument("--juliet", action="store_true", help="Fetch NIST Juliet C/C++, C#, and PHP suites")
    ap.add_argument("--polyglot-upstream", action="store_true", help="Fetch KICS (HCL/JSON), RustSec (TOML), DOMPurify (HTML), libinjection (SQL/HTML)")
    ap.add_argument("--all-external", action="store_true", help="Fetch all external OWASP + BenchProctor + Juliet + KICS/RustSec/DOMPurify/libinjection corpora")
    args = ap.parse_args()

    sources = {s["id"]: s for s in json.loads(SOURCES_FILE.read_text())["sources"]}

    if not any([args.castle, args.batou, args.benchproctor, args.owasp_python, args.owasp_java, args.juliet, args.polyglot_upstream, args.all_external]):
        args.owasp_python = True
        args.owasp_java = True
        args.benchproctor = True

    if args.castle:
        import_castle(sources["castle-c250"])
    if args.batou:
        import_batou(sources["batou-testdata"])
    if args.benchproctor or args.all_external:
        fetch_external(sources["benchproctor"])
    if args.owasp_python or args.all_external:
        fetch_external(sources["owasp-benchmark-python"])
    if args.owasp_java or args.all_external:
        fetch_external(sources["owasp-benchmark-java"])
    if args.juliet or args.all_external:
        fetch_external(sources["juliet-c-cpp"])
        fetch_external(sources["juliet-csharp"])
        fetch_external(sources["juliet-php"])
    if args.polyglot_upstream or args.all_external:
        fetch_external(sources["kics"])
        fetch_external(sources["rustsec-advisory-db"])
        fetch_external(sources["dompurify"])
        fetch_external(sources["libinjection"])


if __name__ == "__main__":
    main()
