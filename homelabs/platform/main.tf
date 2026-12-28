terraform {
  required_version = ">= 1.6.0"
}

variable "source" {
  type    = string
  default = "orders"
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{0,30}$", var.source))
    error_message = "Use a single lower-case source name."
  }
}

output "contract" {
  value = {
    key_prefix  = "landing/${var.source}/"
    read_action = "s3:GetObject"
  }
}
