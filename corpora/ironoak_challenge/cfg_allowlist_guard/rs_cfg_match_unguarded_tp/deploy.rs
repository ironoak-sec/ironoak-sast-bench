use std::process::Command;

pub fn deploy_env(env_name: &str) {
    let cmd = format!("deploy-tool --env {}", env_name);
    let _ = Command::new("sh").arg("-c").arg(cmd).status();
}
