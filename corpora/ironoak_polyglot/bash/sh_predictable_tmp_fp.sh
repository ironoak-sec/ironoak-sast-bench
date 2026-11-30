#!/usr/bin/env bash
set -euo pipefail
f="$(mktemp)"
trap 'rm -f "$f"' EXIT
printf '%s\n' "$1" > "$f"
cat "$f"
