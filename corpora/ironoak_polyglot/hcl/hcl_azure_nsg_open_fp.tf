resource "azurerm_network_security_rule" "ssh_bastion" {
  name                        = "allow-ssh-bastion"
  priority                    = 100
  direction                   = "Inbound"
  access                      = "Allow"
  protocol                    = "Tcp"
  source_address_prefix       = "10.0.1.0/24"
  destination_port_range      = "22"
  resource_group_name         = "rg-prod"
  network_security_group_name = "nsg-web"
}
