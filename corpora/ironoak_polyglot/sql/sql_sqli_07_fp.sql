-- Scoped read-only lookup over non-sensitive columns
SELECT id, sku_code
FROM products
WHERE sku_code = 'catalog_07'
LIMIT 25;
