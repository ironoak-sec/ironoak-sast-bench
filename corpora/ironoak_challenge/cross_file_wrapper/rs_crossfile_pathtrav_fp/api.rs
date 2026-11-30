use crate::service::load_report_safe;

pub fn get_report_endpoint(report_name: String) -> String {
    load_report_safe(&report_name).unwrap_or_default()
}
