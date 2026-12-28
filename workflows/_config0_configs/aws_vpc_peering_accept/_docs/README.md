# AWS VPC Peering Acceptance

## Description

Run this workflow in account A to accept the pending connection and add the route from VPC-A to VPC-B. The resource record includes both VPCs' routing details for `aws_vpc_peering_routes`.

## Required variables

- `vpc_peering_name`
- `vpc_peering_connection_id`
- `vpc_a_id`
- `vpc_a_route_table_id`
- `vpc_a_cidr_block`
- `vpc_b_id`
- `vpc_b_route_table_id`
- `vpc_b_cidr_block`

## Optional variables

- `aws_default_region` defaults to `eu-west-1`

## Dependencies

- Workflow: `config0-hub:::config0_core::tf_executor`
- Execgroup: `config0-hub:::aws_networking::vpc_peering_accept`

## License

GPL-3.0
