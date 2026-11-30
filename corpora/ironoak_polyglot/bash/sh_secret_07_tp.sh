#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_catalog_07!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://catalog.internal/v1/catalog"
