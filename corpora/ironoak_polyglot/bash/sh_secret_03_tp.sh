#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_invoices_03!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://ledger.internal/v1/invoices"
