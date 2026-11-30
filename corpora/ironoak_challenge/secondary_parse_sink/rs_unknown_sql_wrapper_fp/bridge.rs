unsafe extern "C" {
    fn raw_sql_bridge(sql_ptr: *const u8, sql_len: usize) -> i32;
}

pub fn revoke_session_id(raw_id: &str) -> i32 {
    let Ok(id) = raw_id.parse::<u64>() else {
        return -1;
    };
    let q = format!("DELETE FROM sessions WHERE id = {}", id);
    unsafe { raw_sql_bridge(q.as_ptr(), q.len()) }
}
