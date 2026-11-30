pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_invoices_client_safe() -> HttpConfig {
    HttpConfig {
        endpoint: "https://ledger.internal".to_string(),
        danger_accept_invalid_certs: false,
    }
}
