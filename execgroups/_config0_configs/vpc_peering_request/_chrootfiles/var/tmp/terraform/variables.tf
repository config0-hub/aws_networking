variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
}

variable "vpc_peering_name" {
  description = "Name tag for the VPC peering connection"
  type        = string
}

variable "vpc_b_name" {
  description = "Name tag for requester VPC-B"
  type        = string
}

variable "vpc_b_cidr_block" {
  description = "IPv4 CIDR block for requester VPC-B"
  type        = string
}

variable "vpc_a_id" {
  description = "ID of accepter VPC-A"
  type        = string
}

variable "vpc_a_account_id" {
  description = "AWS account ID that owns accepter VPC-A"
  type        = string
}

variable "vpc_a_region" {
  description = "AWS region for the peer provider that reads VPC-A"
  type        = string
}

variable "AWS_ACCESS_KEY_ID_PEER" {
  description = "Access key for the VPC-A account's aliased AWS provider"
  type        = string
  sensitive   = true
}

variable "AWS_SECRET_ACCESS_KEY_PEER" {
  description = "Secret key for the VPC-A account's aliased AWS provider"
  type        = string
  sensitive   = true
}

variable "AWS_SESSION_TOKEN_PEER" {
  description = "Session token for the VPC-A account's aliased AWS provider"
  type        = string
  sensitive   = true
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
