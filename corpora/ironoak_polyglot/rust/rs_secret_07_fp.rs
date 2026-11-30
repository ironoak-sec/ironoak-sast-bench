pub fn catalog_api_headers() -> Result<(String, String), std::env::VarError> {
    let api_key = std::env::var("CATALOG_API_KEY")?;
    Ok(("Authorization".to_string(), api_key))
}
