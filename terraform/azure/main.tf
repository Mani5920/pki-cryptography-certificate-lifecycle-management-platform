terraform { required_version=">= 1.6.0"; required_providers { azurerm={source="hashicorp/azurerm",version="~> 4.0"} } }
provider "azurerm" { features {} }
data "azurerm_client_config" "current" {}
variable "location" { default="uksouth" }
resource "azurerm_resource_group" "pki" { name="rg-pki-portfolio"; location=var.location }
resource "azurerm_log_analytics_workspace" "pki" { name="law-pki-portfolio"; location=azurerm_resource_group.pki.location; resource_group_name=azurerm_resource_group.pki.name; sku="PerGB2018"; retention_in_days=30 }
resource "azurerm_key_vault" "pki" { name="kv-pki-portfolio-demo"; location=azurerm_resource_group.pki.location; resource_group_name=azurerm_resource_group.pki.name; tenant_id=data.azurerm_client_config.current.tenant_id; sku_name="standard"; enable_rbac_authorization=true; soft_delete_retention_days=7; purge_protection_enabled=false }
