pub fn sessions_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_sessions_08998877!";
    ("Authorization", api_password)
}
