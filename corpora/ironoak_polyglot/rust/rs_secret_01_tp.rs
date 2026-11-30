pub fn orders_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_orders_01998877!";
    ("Authorization", api_password)
}
