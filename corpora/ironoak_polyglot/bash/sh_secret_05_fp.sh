#!/usr/bin/env bash
set -euo pipefail
: "${AWS_PROFILE:?AWS_PROFILE must be set}"
aws s3 ls "s3://shipping-labels"
