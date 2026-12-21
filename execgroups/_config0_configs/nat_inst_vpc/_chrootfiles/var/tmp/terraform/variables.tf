variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "us-east-1"
}

variable "enabled" {
  description = "Run one NAT instance when true. When false, keep the Auto Scaling group at zero capacity."
  type        = bool
  default     = true
}

variable "service_name" {
  description = "Prefix for NAT resource names and Name tags"
  type        = string
}

variable "vpc_id" {
  description = "ID of the VPC where the NAT instance will be deployed"
  type        = string
}

variable "public_subnet_id" {
  description = "ID of the public subnet where the NAT instance will be placed"
  type        = string
}

variable "route_table_private_ids" {
  description = "Private route table IDs. Supply at least one. Only the first receives the default IPv4 route."
  type        = list(string)
  default     = []
}

variable "image_id" {
  description = "AMI ID for the NAT instance. An empty string selects the latest matching Amazon Linux 2023 image."
  type        = string
  default     = ""
}

variable "instance_types" {
  description = "List of EC2 instance types to use in the mixed instances policy (in order of preference)"
  type        = list(string)
  default     = ["t3.nano", "t3a.nano", "t3.micro", "t3a.micro", "t3.small", "t3a.small"]
}

variable "use_spot_instance" {
  description = "Use Spot capacity instead of On-Demand capacity"
  type        = bool
  default     = true
}

variable "ssh_key_name" {
  description = "Name of the EC2 key pair to assign to the NAT instance for SSH access"
  type        = string
  default     = ""
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}

variable "user_data_write_files" {
  description = "Additional files to write via cloud-init (see cloud-init write_files documentation for format)"
  type        = list(any)
  default     = []
}

variable "user_data_runcmd" {
  description = "Additional cloud-init commands to run after configure.sh"
  type        = list(list(string))
  default     = []
}

variable "ssm_policy_arn" {
  description = "Systems Manager policy ARN to attach to the instance role"
  type        = string
  default     = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}
