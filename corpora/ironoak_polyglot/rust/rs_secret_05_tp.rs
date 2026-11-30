pub fn shipments_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_shipments_05998877!";
    ("Authorization", api_password)
}
