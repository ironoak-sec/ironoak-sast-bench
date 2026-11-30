INSERT INTO shipments (tracking_id, password_hash)
VALUES ('dispatch_job_5', crypt('initial_pass_5', gen_salt('bf', 12)));
