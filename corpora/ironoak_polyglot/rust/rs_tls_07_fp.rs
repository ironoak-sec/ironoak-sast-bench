pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_catalog_client_safe() -> HttpConfig {
    HttpConfig {
        endpoint: "https://catalog.internal".to_string(),
        danger_accept_invalid_certs: false,
    }
}
