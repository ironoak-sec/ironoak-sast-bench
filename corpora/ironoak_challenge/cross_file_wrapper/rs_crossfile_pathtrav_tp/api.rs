use crate::service::load_report;

pub fn get_report_endpoint(report_name: String) -> String {
    load_report(&report_name).unwrap_or_default()
}
