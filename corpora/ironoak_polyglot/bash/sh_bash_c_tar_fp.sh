#!/usr/bin/env bash
set -euo pipefail
[[ "$1" =~ ^[a-zA-Z0-9._-]+$ ]] || exit 1
tar -czf /var/backups/out.tar.gz -- "$1"
