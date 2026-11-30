#!/usr/bin/env bash
set -euo pipefail
curl --netrc-file /run/secrets/netrc https://db.internal/status
