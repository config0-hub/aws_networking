variable "vpc_name" {
  description = "Name of the VPC where security groups will be created"
  type        = string
}

variable "sg_name" {
  description = "Prefix for group names and Name tags. If null, only the tags use the VPC name as a prefix."
  type        = string
  default     = null
}

variable "vpc_id" {
  description = "ID of the VPC where security groups will be created"
  type        = string
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
