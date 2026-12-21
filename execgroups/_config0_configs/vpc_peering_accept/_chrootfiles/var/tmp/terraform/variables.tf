variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
}

variable "vpc_peering_name" {
  description = "Name tag for the accepted VPC peering connection"
  type        = string
}

variable "vpc_peering_connection_id" {
  description = "ID of the pending VPC peering connection"
  type        = string
}

variable "vpc_a_id" {
  description = "ID of accepter VPC-A"
  type        = string
}

variable "vpc_a_route_table_id" {
  description = "ID of VPC-A's route table"
  type        = string
}

variable "vpc_a_cidr_block" {
  description = "IPv4 CIDR block of VPC-A"
  type        = string
}

variable "vpc_b_id" {
  description = "ID of requester VPC-B"
  type        = string
}

variable "vpc_b_route_table_id" {
  description = "ID of VPC-B's route table"
  type        = string
}

variable "vpc_b_cidr_block" {
  description = "IPv4 CIDR block of VPC-B"
  type        = string
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
