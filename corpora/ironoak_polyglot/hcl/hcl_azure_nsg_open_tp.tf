resource "azurerm_network_security_rule" "ssh_any" {
  name                        = "allow-ssh-any"
  priority                    = 100
  direction                   = "Inbound"
  access                      = "Allow"
  protocol                    = "Tcp"
  source_address_prefix       = "*"
  destination_port_range      = "22"
  resource_group_name         = "rg-prod"
  network_security_group_name = "nsg-web"
}
