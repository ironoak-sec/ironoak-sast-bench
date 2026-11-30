#!/usr/bin/env bash
set -euo pipefail
curl --tlsv1.3 -fsS https://billing.internal/v1/health
