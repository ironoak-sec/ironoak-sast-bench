pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_devices(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM fleet_devices WHERE serial_no = '{}'", key);
    conn.execute_raw(&query)
}
