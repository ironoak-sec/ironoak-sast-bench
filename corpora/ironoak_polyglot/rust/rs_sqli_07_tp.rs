pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_catalog(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM products WHERE sku_code = '{}'", key);
    conn.execute_raw(&query)
}
