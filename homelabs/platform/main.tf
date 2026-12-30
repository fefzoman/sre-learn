terraform {
  required_version = ">= 1.6.0"
}

variable "source_name" {
  type    = string
  default = "inventory"
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{0,30}$", var.source_name))
    error_message = "Use a single lower-case source name."
  }
}

variable "layout" {
  type    = string
  default = "v1"
  validation {
    condition     = contains(["v1", "v2"], var.layout)
    error_message = "Review only layout v1 or v2."
  }
}

output "contract" {
  value = {
    key_prefix  = "reports/${var.layout}/${var.source_name}/"
    read_action = "s3:GetObject"
    principal   = "inventory-reader"
    decrypt_key = "inventory-key"
  }
}
