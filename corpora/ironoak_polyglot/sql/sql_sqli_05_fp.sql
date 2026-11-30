-- Scoped read-only lookup over non-sensitive columns
SELECT id, tracking_id
FROM shipments
WHERE tracking_id = 'shipments_05'
LIMIT 25;
