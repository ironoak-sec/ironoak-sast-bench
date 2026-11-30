use crate::store::read_from_dir;

pub fn load_report(name: &str) -> std::io::Result<String> {
    read_from_dir("/var/data/reports", name)
}
