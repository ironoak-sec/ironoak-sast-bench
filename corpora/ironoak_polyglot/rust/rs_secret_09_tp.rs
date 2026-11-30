pub fn webhooks_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_webhooks_09998877!";
    ("Authorization", api_password)
}
