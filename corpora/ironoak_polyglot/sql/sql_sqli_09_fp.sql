-- Scoped read-only lookup over non-sensitive columns
SELECT id, hook_name
FROM webhook_logs
WHERE hook_name = 'webhooks_09'
LIMIT 25;
