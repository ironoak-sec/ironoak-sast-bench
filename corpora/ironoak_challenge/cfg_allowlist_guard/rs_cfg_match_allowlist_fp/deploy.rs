use std::process::Command;

pub fn deploy_env(env_name: &str) {
    let safe_env = match env_name {
        "prod" => "prod",
        "staging" => "staging",
        _ => return,
    };
    let cmd = format!("deploy-tool --env {}", safe_env);
    let _ = Command::new("sh").arg("-c").arg(cmd).status();
}
