#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_users_02!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://identity.internal/v1/users"
