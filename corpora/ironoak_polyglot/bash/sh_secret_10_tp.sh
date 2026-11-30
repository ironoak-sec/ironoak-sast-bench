#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_devices_10!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://telemetry.internal/v1/devices"
