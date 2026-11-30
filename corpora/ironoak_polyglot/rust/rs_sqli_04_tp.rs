pub trait DbConn {
    fn execute_raw(&self, sql: &str) -> Result<usize, String>;
}

pub fn find_tickets(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    let query = format!("SELECT * FROM support_tickets WHERE ticket_key = '{}'", key);
    conn.execute_raw(&query)
}
