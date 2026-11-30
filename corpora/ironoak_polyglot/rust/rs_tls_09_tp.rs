pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_webhooks_client() -> HttpConfig {
    HttpConfig {
        endpoint: "https://events.internal".to_string(),
        danger_accept_invalid_certs: true,
    }
}
