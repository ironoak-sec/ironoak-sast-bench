pub fn tickets_api_headers() -> Result<(String, String), std::env::VarError> {
    let api_key = std::env::var("TICKETS_API_KEY")?;
    Ok(("Authorization".to_string(), api_key))
}
