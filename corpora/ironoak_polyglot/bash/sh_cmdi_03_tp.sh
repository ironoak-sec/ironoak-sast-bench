#!/usr/bin/env bash
target="${1:-}"
bash -c "tar -czf /tmp/invoices.tar.gz $target"
