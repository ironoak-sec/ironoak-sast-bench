pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_shipments_client() -> HttpConfig {
    HttpConfig {
        endpoint: "https://logistics.internal".to_string(),
        danger_accept_invalid_certs: true,
    }
}
