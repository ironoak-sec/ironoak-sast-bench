#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_reports_06!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://analytics.internal/v1/reports"
