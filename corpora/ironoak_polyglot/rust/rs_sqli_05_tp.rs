pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_shipments(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM shipments WHERE tracking_id = '{}'", key);
    conn.execute_raw(&query)
}
