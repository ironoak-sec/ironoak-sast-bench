#!/usr/bin/env bash
set -euo pipefail
tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "https://auth.internal/releases/sessions.tar.gz" -o "$tmpfile"
sha256sum -c "/etc/checksums/sessions.sha256"
