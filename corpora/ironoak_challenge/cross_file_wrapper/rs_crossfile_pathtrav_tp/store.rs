use std::fs;
use std::path::Path;

pub fn read_from_dir(base: &str, rel: &str) -> std::io::Result<String> {
    let target = Path::new(base).join(rel);
    fs::read_to_string(target)
}
