INSERT INTO invoices (invoice_no, password_hash)
VALUES ('billing_worker_3', crypt('initial_pass_3', gen_salt('bf', 12)));
