# NAT Instance Module for OpenTofu/Terraform

This module runs one NAT instance in an Auto Scaling group. The launch template assigns a public IP and runs `configure.sh` to enable forwarding and update the private default route.

Supply at least one ID in `route_table_private_ids`. The launch template and IAM policy both use only the first entry. Setting `enabled` to `false` sets the group capacity to zero but still creates the launch template and IAM policy.

## Usage

```hcl
module "nat_instance" {
  source = "./path/to/module"

  service_name            = "myapp"
  vpc_id                  = "vpc-12345678"
  public_subnet_id        = "subnet-12345678"
  route_table_private_ids = ["rtb-12345678"]

  # Optional parameters
  use_spot_instance = true
  ssh_key_name      = "my-key-pair"
  instance_types    = ["t3.nano", "t3a.nano"]
  cloud_tags = {
    Environment = "Production"
  }
}
```

## Requirements

- OpenTofu or Terraform `>= 1.1.0`
- AWS provider `~> 5.0`

## Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| aws_default_region | AWS Region for the resources | `string` | `"us-east-1"` | no |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |
| enabled | Whether to enable the NAT instance (resources will still be created but ASG will have 0 instances if false) | `bool` | `true` | no |
| image_id | AMI ID for the NAT instance (defaults to latest Amazon Linux 2023 if not specified) | `string` | `""` | no |
| instance_types | List of EC2 instance types to use in the mixed instances policy (in order of preference) | `list(string)` | `["t3.nano", "t3a.nano", "t3.micro", "t3a.micro", "t3.small", "t3a.small"]` | no |
| public_subnet_id | ID of the public subnet where the NAT instance will be placed | `string` | - | yes |
| route_table_private_ids | Supply at least one private route table ID. Only the first is used. | `list(string)` | `[]` | yes |
| service_name | Name of the service/component for resource naming and tagging | `string` | - | yes |
| ssh_key_name | Name of the EC2 key pair to assign to the NAT instance for SSH access | `string` | `""` | no |
| ssm_policy_arn | Systems Manager policy ARN to attach to the instance role | `string` | `"arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"` | no |
| use_spot_instance | Whether to use spot instances (lower cost but may be terminated) or on-demand instances | `bool` | `true` | no |
| user_data_runcmd | Additional commands to run via cloud-init (see cloud-init runcmd documentation for format) | `list(list(string))` | `[]` | no |
| user_data_write_files | Additional files to write via cloud-init (see cloud-init write_files documentation for format) | `list(any)` | `[]` | no |
| vpc_id | ID of the VPC where the NAT instance will be deployed | `string` | - | yes |

## Outputs

| Name | Description |
|------|-------------|
| arn | ARN of the Auto Scaling Group for the NAT instance |

## Availability and access

The Auto Scaling group runs at most one instance. Traffic stops during replacement, including after a Spot interruption. The security group permits SSH from any IPv4 address.

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
