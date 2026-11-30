#!/usr/bin/env bash
echo "$1" > /tmp/app_export.lock
cat /tmp/app_export.lock
