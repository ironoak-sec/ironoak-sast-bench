#!/usr/bin/env bash
set -euo pipefail
tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "https://catalog.internal/releases/catalog.tar.gz" -o "$tmpfile"
sha256sum -c "/etc/checksums/catalog.sha256"
