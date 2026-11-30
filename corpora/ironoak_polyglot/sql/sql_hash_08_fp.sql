INSERT INTO user_sessions (session_tag, password_hash)
VALUES ('session_gc_8', crypt('initial_pass_8', gen_salt('bf', 12)));
