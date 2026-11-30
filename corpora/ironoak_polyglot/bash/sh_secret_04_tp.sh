#!/usr/bin/env bash
DB_ADMIN_PASSWORD="ProdBashHardcodedPass_tickets_04!"
export DB_ADMIN_PASSWORD
curl -u "admin:$DB_ADMIN_PASSWORD" "https://helpdesk.internal/v1/tickets"
