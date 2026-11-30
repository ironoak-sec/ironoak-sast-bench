use std::process::Command;

pub fn inspect_shipments(user_arg: &str) -> std::io::Result<String> {
    let cmd = format!("ls -la /srv/shipments/{}", user_arg);
    let out = Command::new("sh").arg("-c").arg(cmd).output()?;
    Ok(String::from_utf8_lossy(&out.stdout).into_owned())
}
