variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "vpc_name" {
  description = "The name of the VPC"
  type        = string
  default     = "default_vpc_name_config0"
}

variable "vpc_tags" {
  description = "Additional tags to apply to VPC resources"
  type        = map(string)
  default     = {}
}

variable "public_subnet_tags" {
  description = "Additional tags to apply to public subnets"
  type        = map(string)
  default     = { "kubernetes.io/role/elb" : "1" }
}

variable "private_subnet_tags" {
  description = "Additional tags to apply to private subnets"
  type        = map(string)
  default     = { "kubernetes.io/role/internal_elb" : "1" }
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}

variable "base_cidr" {
  description = "First two octets of the VPC /16 network, for example 10.11"
  type        = string
  default     = "10.11"
}

variable "num_of_subnets" {
  description = "Number of Availability Zones. Each gets one public and one private subnet."
  type        = number
  default     = 2
}

variable "enable_ssm_endpoints" {
  description = "Create interface endpoints for ssm, ssmmessages and ec2messages in the private subnets"
  type        = bool
  default     = false
}

variable "enable_nat_gateway" {
  description = "Create one public NAT gateway and route private IPv4 internet traffic through it"
  type        = bool
  default     = false
}
