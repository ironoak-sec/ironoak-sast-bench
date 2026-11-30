pub trait DbConn {
    fn execute_bound(&self, sql: &str, params: &[&str]) -> Result<usize, String>;
}

pub fn find_users_safe(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    conn.execute_bound("SELECT * FROM accounts WHERE username = $1", &[key])
}
