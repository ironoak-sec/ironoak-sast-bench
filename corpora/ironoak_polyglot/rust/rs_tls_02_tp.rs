pub struct HttpConfig {
    pub endpoint: String,
    pub danger_accept_invalid_certs: bool,
}

pub fn build_users_client() -> HttpConfig {
    HttpConfig {
        endpoint: "https://identity.internal".to_string(),
        danger_accept_invalid_certs: true,
    }
}
