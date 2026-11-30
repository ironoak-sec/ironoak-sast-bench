pub fn devices_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_devices_10998877!";
    ("Authorization", api_password)
}
