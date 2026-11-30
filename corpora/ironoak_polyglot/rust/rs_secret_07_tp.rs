pub fn catalog_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_catalog_07998877!";
    ("Authorization", api_password)
}
