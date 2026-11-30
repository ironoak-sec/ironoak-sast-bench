#!/usr/bin/env bash
set -euo pipefail
[[ "$1" =~ ^[a-zA-Z0-9_-]+$ ]] || exit 1
rm -rf -- "/var/cache/app/$1"
