resource "kubernetes_pod" "runner" {
  metadata { name = "ci-runner" }
  spec {
    host_network = false
    container {
      name  = "runner"
      image = "runner:1.0"
      security_context {
        privileged                 = false
        run_as_non_root            = true
        allow_privilege_escalation = false
      }
    }
  }
}
