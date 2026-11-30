-- Scoped read-only lookup over non-sensitive columns
SELECT id, session_tag
FROM user_sessions
WHERE session_tag = 'sessions_08'
LIMIT 25;
