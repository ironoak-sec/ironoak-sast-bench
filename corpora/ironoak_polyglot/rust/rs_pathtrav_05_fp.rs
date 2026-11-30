use std::fs;
use std::path::{Component, Path, PathBuf};

pub fn load_shipments_doc_safe(user_file: &str) -> std::io::Result<String> {
    let rel = Path::new(user_file);
    if rel.components().any(|c| !matches!(c, Component::Normal(_))) {
        return Err(std::io::Error::new(std::io::ErrorKind::PermissionDenied, "traversal"));
    }
    let base = PathBuf::from("/srv/shipments").canonicalize()?;
    let target = base.join(rel).canonicalize()?;
    if !target.starts_with(&base) {
        return Err(std::io::Error::new(std::io::ErrorKind::PermissionDenied, "escape"));
    }
    fs::read_to_string(target)
}
