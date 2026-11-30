#!/usr/bin/env bash
set -euo pipefail
tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "https://helpdesk.internal/releases/tickets.tar.gz" -o "$tmpfile"
sha256sum -c "/etc/checksums/tickets.sha256"
