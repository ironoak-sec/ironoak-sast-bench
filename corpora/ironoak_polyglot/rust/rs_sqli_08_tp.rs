pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_sessions(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM user_sessions WHERE session_tag = '{}'", key);
    conn.execute_raw(&query)
}
