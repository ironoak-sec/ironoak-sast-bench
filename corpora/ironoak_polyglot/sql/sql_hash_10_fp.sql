INSERT INTO fleet_devices (serial_no, password_hash)
VALUES ('fleet_updater_10', crypt('initial_pass_10', gen_salt('bf', 12)));
