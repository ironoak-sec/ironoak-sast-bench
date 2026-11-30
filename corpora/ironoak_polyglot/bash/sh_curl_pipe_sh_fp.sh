#!/usr/bin/env bash
set -euo pipefail
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL https://install.example/pkg.tar.gz -o "$tmp"
sha256sum -c /etc/sums/pkg.sha256
