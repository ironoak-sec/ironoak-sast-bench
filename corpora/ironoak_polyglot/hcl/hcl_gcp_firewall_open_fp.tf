resource "google_compute_firewall" "iap_ssh" {
  name          = "iap-ssh-only"
  network       = "prod-vpc"
  source_ranges = ["35.235.240.0/20"]
  allow {
    protocol = "tcp"
    ports    = ["22"]
  }
}
