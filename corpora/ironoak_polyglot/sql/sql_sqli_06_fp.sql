-- Scoped read-only lookup over non-sensitive columns
SELECT id, report_slug
FROM audit_reports
WHERE report_slug = 'reports_06'
LIMIT 25;
