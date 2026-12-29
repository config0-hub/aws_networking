variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "eu-west-1"
}

variable "public_subnet_id" {
  description = "The ID of the public subnet where the NAT Gateway will be deployed"
  type        = string
}

variable "private_route_table_id" {
  description = "Private route table that receives the default IPv4 route"
  type        = string
}

variable "nat_gateway_name" {
  description = "Name tag for the public NAT gateway"
  type        = string
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
