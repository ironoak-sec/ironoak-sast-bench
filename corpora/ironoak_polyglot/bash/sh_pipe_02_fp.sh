#!/usr/bin/env bash
set -euo pipefail
tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "https://identity.internal/releases/users.tar.gz" -o "$tmpfile"
sha256sum -c "/etc/checksums/users.sha256"
