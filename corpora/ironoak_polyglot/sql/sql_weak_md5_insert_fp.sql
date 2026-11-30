INSERT INTO users (email, password_hash) VALUES ('ops@corp.local', crypt('bootstrap', gen_salt('bf', 12)));
