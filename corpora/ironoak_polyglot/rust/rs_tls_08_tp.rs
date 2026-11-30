pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_sessions_client() -> HttpConfig {
    HttpConfig {
        endpoint: "https://auth.internal".to_string(),
        danger_accept_invalid_certs: true,
    }
}
