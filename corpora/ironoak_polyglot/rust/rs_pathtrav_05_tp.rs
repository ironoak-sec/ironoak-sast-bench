use std::fs;
use std::path::PathBuf;

pub fn load_shipments_doc(user_file: &str) -> std::io::Result<String> {
    let mut p = PathBuf::from("/srv/shipments");
    p.push(user_file);
    fs::read_to_string(p)
}
