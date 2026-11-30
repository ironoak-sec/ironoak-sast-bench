resource "google_compute_firewall" "allow_all_ssh" {
  name          = "allow-all-ssh"
  network       = "default"
  source_ranges = ["0.0.0.0/0"]
  allow {
    protocol = "tcp"
    ports    = ["22", "3389"]
  }
}
