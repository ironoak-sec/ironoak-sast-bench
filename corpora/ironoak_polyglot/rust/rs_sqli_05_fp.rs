pub trait DbConn {
    fn execute_bound(&self, sql: &str, params: &[&str]) -> Result<usize, String>;
}

pub fn find_shipments_safe(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    conn.execute_bound("SELECT * FROM shipments WHERE tracking_id = $1", &[key])
}
