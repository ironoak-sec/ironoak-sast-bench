pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_webhooks(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM webhook_logs WHERE hook_name = '{}'", key);
    conn.execute_raw(&query)
}
