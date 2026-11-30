pub fn invoices_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_invoices_03998877!";
    ("Authorization", api_password)
}
