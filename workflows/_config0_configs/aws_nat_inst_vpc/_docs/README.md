# AWS NAT Instance with Auto Scaling Group

## Description
The workflow sorts `public_subnet_ids` and runs a NAT instance in the first subnet. The instance configures the default route in `private_route_table_id`. Config0 records the Auto Scaling group rather than the instance because the group can replace the instance.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| service_name | NAT instance service name | &nbsp; |
| vpc_id | VPC ID | &nbsp; |
| public_subnet_ids | Comma-separated public subnet IDs where NAT instance will be deployed | &nbsp; |
| private_route_table_id | Private route table ID for routing through NAT | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| instance_types | EC2 instance types for NAT instance | `t3.nano,t3a.nano,t3.micro,t3a.micro,t3.small,t3a.small` |
| ssh_key_name | EC2 key pair name for SSH access to the NAT instance | `null` |
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_networking::nat_inst_vpc](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_networking/nat_inst_vpc/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
