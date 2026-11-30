pub trait DbConn {
    fn execute_bound(&self, sql: &str, params: &[&str]) -> Result<usize, String>;
}

pub fn find_reports_safe(conn: &dyn DbConn, key: &str) -> Result<usize, String> {
    conn.execute_bound("SELECT * FROM audit_reports WHERE report_slug = $1", &[key])
}
