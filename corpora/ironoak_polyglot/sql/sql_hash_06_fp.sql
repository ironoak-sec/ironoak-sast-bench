INSERT INTO audit_reports (report_slug, password_hash)
VALUES ('report_runner_6', crypt('initial_pass_6', gen_salt('bf', 12)));
