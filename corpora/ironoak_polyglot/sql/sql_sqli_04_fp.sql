-- Scoped read-only lookup over non-sensitive columns
SELECT id, ticket_key
FROM support_tickets
WHERE ticket_key = 'tickets_04'
LIMIT 25;
