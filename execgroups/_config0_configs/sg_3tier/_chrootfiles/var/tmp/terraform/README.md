# AWS Network Security Groups Module

This module creates four security groups in an existing VPC. All four allow outbound traffic and TCP and UDP traffic within the same group.

| Group | Additional inbound traffic |
| --- | --- |
| Bastion | SSH and HTTPS from any IPv4 address |
| Web | HTTP and HTTPS from any IPv4 address, SSH from bastion |
| API | All traffic from web, SSH from bastion |
| Database | All traffic from API, SSH from bastion |

## Naming

With `sg_name` unset the four groups keep their original names: the security-group `name` is the bare tier (`bastion`, `web`, `api`, `database`) and the `Name` tag is `<vpc_name>-bastion|web|api|database`. With `sg_name` set, both the `name` and the `Name` tag become `<sg_name>-bastion|web|api|database`.

AWS security-group names are unique inside a VPC. Set `sg_name` when the VPC already carries a set of these groups (the `aws_vpc_simple` workflow creates one set per VPC under the VPC's name) and this run should own a separate set, for example a run_definition that replays its own security-group Terraform inside a shared VPC.

## Usage

```hcl
module "security_groups" {
  source = "./path/to/module"

  vpc_id   = "vpc-1234567890abcdef0"
  vpc_name = "my-vpc"
  sg_name  = "my-project" # optional; unset keeps the bare tier names

  cloud_tags = {
    Environment = "Production"
    Project     = "MyApp"
  }
}
```

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| vpc_id | ID of the VPC where security groups will be created | `string` | n/a | yes |
| vpc_name | Name of the VPC where security groups will be created | `string` | n/a | yes |
| sg_name | Prefix for the four security-group names and Name tags (`<sg_name>-bastion\|web\|api\|database`); unset keeps the bare tier names and `<vpc_name>-<tier>` tags | `string` | `null` | no |
| aws_default_region | Default AWS region for resource deployment | `string` | `"us-east-1"` | no |
| cloud_tags | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |

## Outputs

| Name | Description |
|------|-------------|
| bastion_sg_id | ID of the bastion security group |
| web_sg_id | ID of the web security group |
| api_sg_id | ID of the API security group |
| db_sg_id | ID of the database security group |

## Security Considerations

- The Bastion security group allows SSH (port 22) access from anywhere (0.0.0.0/0)
- Consider restricting SSH access to specific IP addresses or ranges for production environments
- All security groups include rules that allow TCP and UDP traffic within the same security group

## Requirements

- OpenTofu or Terraform `>= 1.1.0`
- AWS provider `~> 5.0`

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
