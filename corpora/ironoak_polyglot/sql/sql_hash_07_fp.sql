INSERT INTO products (sku_code, password_hash)
VALUES ('catalog_sync_7', crypt('initial_pass_7', gen_salt('bf', 12)));
