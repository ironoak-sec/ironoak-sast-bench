#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_orders_01!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://billing.internal/v1/orders"
