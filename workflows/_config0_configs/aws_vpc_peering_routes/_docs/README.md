# AWS VPC Peering Routes

## Description

Run this workflow in account B after `aws_vpc_peering_accept` succeeds in account A. The workflow adds a route for `vpc_a_cidr_block` to VPC-B's route table.

## Required variables

- `vpc_peering_name`
- `vpc_peering_connection_id`
- `vpc_b_route_table_id`
- `vpc_a_cidr_block`

## Optional variables

- `aws_default_region` defaults to `eu-west-1`

## Dependencies

- Workflow: `config0-hub:::config0_core::tf_executor`
- Execgroup: `config0-hub:::aws_networking::vpc_peering_routes`

## License

GPL-3.0
