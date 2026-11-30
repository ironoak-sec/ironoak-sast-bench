pub fn reports_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_reports_06998877!";
    ("Authorization", api_password)
}
