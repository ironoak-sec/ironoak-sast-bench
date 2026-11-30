pub fn shipments_api_headers() -> Result<(String, String), std::env::VarError> {
    let api_key = std::env::var("SHIPMENTS_API_KEY")?;
    Ok(("Authorization".to_string(), api_key))
}
