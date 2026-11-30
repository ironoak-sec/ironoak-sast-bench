#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_shipments_05!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://logistics.internal/v1/shipments"
