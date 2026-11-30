INSERT INTO orders (order_code, password_hash)
VALUES ('orders_reader_1', crypt('initial_pass_1', gen_salt('bf', 12)));
