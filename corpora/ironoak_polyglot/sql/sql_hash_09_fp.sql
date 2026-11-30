INSERT INTO webhook_logs (hook_name, password_hash)
VALUES ('webhook_relay_9', crypt('initial_pass_9', gen_salt('bf', 12)));
