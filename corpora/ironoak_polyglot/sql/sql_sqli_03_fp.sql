-- Scoped read-only lookup over non-sensitive columns
SELECT id, invoice_no
FROM invoices
WHERE invoice_no = 'invoices_03'
LIMIT 25;
