pub trait DbConn {
    fn execute_bound(&self, sql: &str, params: &[&str]) -> Result<usize, String>;
}

pub fn find_tickets_safe(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    conn.execute_bound("SELECT * FROM support_tickets WHERE ticket_key = $1", &[key])
}
