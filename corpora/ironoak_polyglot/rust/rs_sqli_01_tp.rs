pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_orders(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM orders WHERE order_code = '{}'", key);
    conn.execute_raw(&query)
}
