resource "azurerm_storage_account" "blobs" {
  name                      = "corpblobsprod"
  resource_group_name       = "rg-prod"
  location                  = "eastus"
  account_tier              = "Standard"
  account_replication_type  = "LRS"
  enable_https_traffic_only = false
  min_tls_version           = "TLS1_0"
  allow_blob_public_access  = true
}
