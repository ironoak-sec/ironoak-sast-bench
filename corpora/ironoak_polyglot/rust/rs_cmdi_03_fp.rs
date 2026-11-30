use std::process::Command;

pub fn inspect_invoices_safe(user_arg: &str) -> std::io::Result<String> {
    if !user_arg.chars().all(|c| c.is_ascii_alphanumeric() || c == '_') {
        return Err(std::io::Error::new(std::io::ErrorKind::InvalidInput, "invalid"));
    }
    let path = format!("/srv/invoices/{}", user_arg);
    let out = Command::new("/bin/ls").arg("-la").arg(path).output()?;
    Ok(String::from_utf8_lossy(&out.stdout).into_owned())
}
