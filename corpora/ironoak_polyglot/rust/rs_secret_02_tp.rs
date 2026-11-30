pub fn users_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_users_02998877!";
    ("Authorization", api_password)
}
