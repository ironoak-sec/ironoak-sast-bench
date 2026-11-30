INSERT INTO accounts (username, password_hash)
VALUES ('accounts_svc_2', crypt('initial_pass_2', gen_salt('bf', 12)));
