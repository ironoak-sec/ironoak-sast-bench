use std::fs;
use std::path::Path;

pub fn read_from_dir_safe(base: &str, rel: &str) -> std::io::Result<String> {
    let root = fs::canonicalize(base)?;
    let target = fs::canonicalize(Path::new(&root).join(rel))?;
    if !target.starts_with(&root) {
        return Err(std::io::Error::new(std::io::ErrorKind::PermissionDenied, "escape"));
    }
    fs::read_to_string(target)
}
