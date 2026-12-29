# AWS NAT Gateway

## Description
The workflow sorts `public_subnet_ids` and places one NAT gateway in the first subnet. It routes outbound IPv4 traffic from `private_route_table_id` through that gateway.

## Variables

### Required

| Name | Description | Default |
|------|-------------|---------|
| nat_gateway_name | Identifier for the NAT Gateway | &nbsp; |
| public_subnet_ids | Comma-separated public subnet IDs for NAT Gateway placement | &nbsp; |
| private_route_table_id | Private route table ID for NAT Gateway configuration | &nbsp; |

### Optional

| Name | Description | Default |
|------|-------------|---------|
| aws_default_region | AWS region | `eu-west-1` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_networking::natgw_vpc](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_networking/natgw_vpc/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
