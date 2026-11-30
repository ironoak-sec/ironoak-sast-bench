#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_webhooks_09!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://events.internal/v1/webhooks"
