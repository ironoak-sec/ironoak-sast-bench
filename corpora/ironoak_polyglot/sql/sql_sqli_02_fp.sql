-- Scoped read-only lookup over non-sensitive columns
SELECT id, username
FROM accounts
WHERE username = 'users_02'
LIMIT 25;
