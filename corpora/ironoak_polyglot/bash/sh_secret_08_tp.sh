#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_sessions_08!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://auth.internal/v1/sessions"
