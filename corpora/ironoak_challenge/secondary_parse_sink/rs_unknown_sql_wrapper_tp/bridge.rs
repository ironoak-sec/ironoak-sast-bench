unsafe extern "C" {
    fn raw_sql_bridge(sql_ptr: *const u8, sql_len: usize) -> i32;
}

pub fn revoke_token(user_token: &str) -> i32 {
    let q = format!("DELETE FROM sessions WHERE token = '{}'", user_token);
    unsafe { raw_sql_bridge(q.as_ptr(), q.len()) }
}
