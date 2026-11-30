pub trait DbConn {
    fn execute_bound(&self, sql: &str, params: &[&str]) -> Result<usize, String>;
}

pub fn find_sessions_safe(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    conn.execute_bound("SELECT * FROM user_sessions WHERE session_tag = $1", &[key])
}
