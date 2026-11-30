#!/usr/bin/env bash
DB_ADMIN_PASSWORD="HardcodedBashProdPass99!"
curl -u "admin:$DB_ADMIN_PASSWORD" https://db.internal/status
