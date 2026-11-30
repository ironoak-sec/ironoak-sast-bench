pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_reports_client_safe() -> HttpConfig {
    HttpConfig {
        endpoint: "https://analytics.internal".to_string(),
        danger_accept_invalid_certs: false,
    }
}
