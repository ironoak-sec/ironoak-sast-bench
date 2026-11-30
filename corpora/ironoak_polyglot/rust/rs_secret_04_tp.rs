pub fn tickets_api_headers() -> (&'static str, &'static str) {
    let api_password = "HardcodedProdSecret_tickets_04998877!";
    ("Authorization", api_password)
}
