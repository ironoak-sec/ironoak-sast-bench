-- Scoped read-only lookup over non-sensitive columns
SELECT id, order_code
FROM orders
WHERE order_code = 'orders_01'
LIMIT 25;
