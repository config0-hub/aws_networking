"""
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from config0_publisher.terraform import TFConstructor


def run(wf):
    """Accept peering in account A and route traffic from VPC-A to VPC-B."""
    vpc_peering_name = wf.required("vpc_peering_name",
                                   tags="tfvar,db",
                                   types="str")
    wf.required("vpc_peering_connection_id",
                tags="tfvar",
                types="str")
    wf.required("vpc_a_id",
                tags="tfvar",
                types="str")
    wf.required("vpc_a_route_table_id",
                tags="tfvar",
                types="str")
    wf.required("vpc_a_cidr_block",
                tags="tfvar",
                types="str")
    wf.required("vpc_b_id",
                tags="tfvar",
                types="str")
    wf.required("vpc_b_route_table_id",
                tags="tfvar",
                types="str")
    wf.required("vpc_b_cidr_block",
                tags="tfvar",
                types="str")
    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_networking::vpc_peering_accept",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    wf.vars.timeout = 600

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        tf_runtime="tofu:1.13.11",
        resource_name=vpc_peering_name,
        resource_type="vpc_peering_accept",
    )

    tf.include(
        keys=[
            "vpc_peering_connection_id",
            "vpc_peering_status",
            "vpc_a_route_id",
            "vpc_a_route_table_id",
            "vpc_a_cidr_block",
            "vpc_a_id",
            "vpc_b_route_table_id",
            "vpc_b_cidr_block",
            "vpc_b_id",
        ],
        values={
            "aws_default_region": aws_default_region,
            "name": vpc_peering_name,
            "vpc_peering_name": vpc_peering_name,
            "labels": {
                "provider": "aws",
                "component": "vpc-peering-accept",
            },
        },
    )
    tf.output(keys=[
        "vpc_peering_connection_id",
        "vpc_peering_status",
        "vpc_a_route_id",
        "vpc_a_route_table_id",
        "vpc_a_cidr_block",
        "vpc_a_id",
        "vpc_b_route_table_id",
        "vpc_b_cidr_block",
        "vpc_b_id",
    ])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
