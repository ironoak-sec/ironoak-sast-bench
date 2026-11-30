pub fn write_invoices_unchecked(buf: &mut [u8], idx: usize, val: u8) {
    unsafe {
        *buf.as_mut_ptr().add(idx) = val;
    }
}
