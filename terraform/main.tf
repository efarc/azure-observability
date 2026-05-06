provider "azurerm" {
  features {}
}

resource "azurerm_container_registry" "acr" {
  name                = "acrobservability101"
  resource_group_name = "rg-aks-observability-dev"
  location            = "southeastasia"
  sku                 = "Basic"
  admin_enabled       = false
}

resource "azurerm_kubernetes_cluster" "aks" {
  name                = "aks-observability-dev"
  location            = "southeastasia"
  resource_group_name = "rg-aks-observability-dev"
  dns_prefix          = "aksobsdev"
  sku_tier            = "Free"

  default_node_pool {
    name       = "system"
    node_count = 1
    vm_size    = "Standard_B2s_v2"
  }

  identity {
    type = "SystemAssigned"
  }

}

resource "azurerm_role_assignment" "acr_pull" {
  principal_id                     = azurerm_kubernetes_cluster.aks.kubelet_identity[0].object_id
  role_definition_name             = "AcrPull"
  scope                            = azurerm_container_registry.acr.id
  skip_service_principal_aad_check = true
}

