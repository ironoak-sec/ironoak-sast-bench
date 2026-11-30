resource "google_storage_bucket_iam_member" "public_data" {
  bucket = "corp-analytics-lake"
  role   = "roles/storage.objectViewer"
  member = "allUsers"
}
