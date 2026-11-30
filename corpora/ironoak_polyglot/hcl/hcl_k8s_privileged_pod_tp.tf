resource "kubernetes_pod" "runner" {
  metadata { name = "ci-runner" }
  spec {
    host_network = true
    container {
      name  = "runner"
      image = "runner:1.0"
      security_context {
        privileged  = true
        run_as_user = 0
      }
    }
  }
}
