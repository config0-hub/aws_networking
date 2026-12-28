# AWS VPC with Security Groups

## Description
The workflow creates a VPC with public and private subnets, then calls `aws_sg` to create the security groups. Set `eks_cluster` to add the cluster tag to the VPC and load balancer tags to the subnets. The tags apply when the VPC is created. Setting `eks_cluster` on a later run adds no tags.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| vpc_name | VPC name | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| vpc_id | VPC ID passed to the security group workflow | `null` |
| eks_cluster | EKS cluster name | &nbsp; |
| aws_default_region | AWS region | `eu-west-1` |
| enable_ssm_endpoints | Opt-in: create ssm/ssmmessages/ec2messages interface endpoints for no-public-IP SSM-managed hosts | `false` |
| enable_nat_gateway | Opt-in: create a NAT gateway in the first public subnet and route private-subnet egress through it | `false` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](https://api-app.config0.com/web_api/v1.0/stacks/config0-hub/tf_executor)
- [config0-hub:::aws_networking::aws_sg](https://api-app.config0.com/web_api/v1.0/stacks/config0-hub/aws_sg)

### Execgroups
- [config0-hub:::aws_networking::vpc_simple](https://api-app.config0.com/web_api/v1.0/exec/groups/config0-hub/aws_networking/vpc_simple)

### Scripts
- `config0-hub:::terraform::resource_wrapper` runs the VPC execgroup.

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
