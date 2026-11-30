-- Scoped read-only lookup over non-sensitive columns
SELECT id, serial_no
FROM fleet_devices
WHERE serial_no = 'devices_10'
LIMIT 25;
