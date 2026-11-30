#!/usr/bin/env bash
set -euo pipefail
tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "https://ledger.internal/releases/invoices.tar.gz" -o "$tmpfile"
sha256sum -c "/etc/checksums/invoices.sha256"
