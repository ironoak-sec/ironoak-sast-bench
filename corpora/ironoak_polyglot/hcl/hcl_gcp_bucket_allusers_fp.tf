resource "google_storage_bucket_iam_member" "svc_data" {
  bucket = "corp-analytics-lake"
  role   = "roles/storage.objectViewer"
  member = "serviceAccount:analytics@corp.iam.gserviceaccount.com"
}
