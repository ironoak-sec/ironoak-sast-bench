INSERT INTO support_tickets (ticket_key, password_hash)
VALUES ('support_agent_4', crypt('initial_pass_4', gen_salt('bf', 12)));
