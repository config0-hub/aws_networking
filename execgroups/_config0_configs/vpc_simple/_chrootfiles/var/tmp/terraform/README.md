# AWS VPC Module

This module creates a VPC with one public and one private subnet per Availability Zone. Public subnets use an internet gateway. Both route tables have gateway endpoints for S3 and DynamoDB.

The NAT gateway and Systems Manager interface endpoints are separate options. Both are off by default.

## Requirements

- OpenTofu or Terraform `>= 1.1.0`
- AWS provider `~> 5.0`

## Usage

```hcl
module "vpc" {
  source = "./path/to/module"

  vpc_name           = "my-application-vpc"
  aws_default_region = "us-west-2"

  cloud_tags = {
    Environment = "Production"
    Owner       = "DevOps Team"
  }
}
```

## Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| aws_default_region | The AWS region where resources will be created | string | `"us-east-1"` | no |
| vpc_name | The name of the VPC | string | `"default_vpc_name_config0"` | no |
| vpc_tags | Additional tags to apply to VPC resources | map(string) | `{}` | no |
| public_subnet_tags | Additional tags to apply to public subnets | map(string) | `{"kubernetes.io/role/elb": "1"}` | no |
| private_subnet_tags | Additional tags to apply to private subnets | map(string) | `{"kubernetes.io/role/internal_elb": "1"}` | no |
| cloud_tags | Default tags for AWS resources that support tagging | map(string) | `{}` | no |
| base_cidr | First two octets of the VPC network | string | `"10.11"` | no |
| num_of_subnets | Number of zones with one public and one private subnet each | number | `2` | no |
| enable_ssm_endpoints | Create interface endpoints for `ssm`, `ssmmessages` and `ec2messages` | bool | `false` | no |
| enable_nat_gateway | Route private internet traffic through one NAT gateway | bool | `false` | no |

## Outputs

| Name | Description |
|------|-------------|
| vpc_id | The ID of the VPC |
| vpc_name | The name of the VPC |
| id | The ID of the VPC (duplicate of vpc_id) |
| name | The name of the VPC (duplicate of vpc_name) |
| vpc | The name of the VPC (duplicate of vpc_name) |
| public_route_table_id | The ID of the public route table |
| private_route_table_id | The ID of the private route table |
| public_subnet_ids | Comma-separated list of public subnet IDs |
| private_subnet_ids | Comma-separated list of private subnet IDs |
| public_subnets | Public subnet details keyed by Availability Zone |
| private_subnets | Private subnet details keyed by Availability Zone |
| availability_zones | Selected Availability Zones |

## Default networks

With `base_cidr = "10.11"` and `num_of_subnets = 2`, the VPC uses `10.11.0.0/16`. The first two available zones get these subnets:

| Zone | Public | Private |
| --- | --- | --- |
| First | `10.11.101.0/24` | `10.11.201.0/24` |
| Second | `10.11.102.0/24` | `10.11.202.0/24` |

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
