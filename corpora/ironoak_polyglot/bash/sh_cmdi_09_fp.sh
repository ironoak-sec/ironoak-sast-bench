#!/usr/bin/env bash
set -euo pipefail
target="${1:-}"
if [[ ! "$target" =~ ^[a-zA-Z0-9._-]+$ ]]; then
  exit 1
fi
tar -czf "/var/backups/webhooks.tar.gz" -- "$target"
