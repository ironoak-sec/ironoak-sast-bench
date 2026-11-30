pub fn write_shipments_checked(buf: &mut [u8], idx: usize, val: u8) -> bool {
    if let Some(slot) = buf.get_mut(idx) {
        *slot = val;
        true
    } else {
        false
    }
}
