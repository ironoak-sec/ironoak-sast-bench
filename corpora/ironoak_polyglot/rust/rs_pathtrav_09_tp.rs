use std::fs;
use std::path::PathBuf;

pub fn load_webhooks_doc(user_file: &str) -> std::io::Result<String> {
    let mut p = PathBuf::from("/srv/webhooks");
    p.push(user_file);
    fs::read_to_string(p)
}
