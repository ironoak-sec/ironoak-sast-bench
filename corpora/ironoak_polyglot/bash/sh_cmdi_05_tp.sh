#!/usr/bin/env bash
target="${1:-}"
bash -c "tar -czf /tmp/shipments.tar.gz $target"
