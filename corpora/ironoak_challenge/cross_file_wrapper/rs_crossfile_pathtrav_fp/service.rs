use crate::store::read_from_dir_safe;

pub fn load_report_safe(name: &str) -> std::io::Result<String> {
    read_from_dir_safe("/var/data/reports", name)
}
