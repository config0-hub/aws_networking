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


def run(workflowargs):
    """Create VPC-B and request peering with VPC-A using the peer connection."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="vpc_peering_name",
                                tags="tfvar,db",
                                types="str")
    workflow.parse.add_required(key="vpc_b_name",
                                tags="tfvar,db",
                                types="str")
    workflow.parse.add_optional(key="vpc_b_cidr_block",
                                default="10.21.0.0/16",
                                tags="tfvar,db",
                                types="str")
    workflow.parse.add_required(key="vpc_a_id",
                                tags="tfvar",
                                types="str")
    workflow.parse.add_required(key="vpc_a_account_id",
                                tags="tfvar",
                                types="str")
    workflow.parse.add_required(key="vpc_a_region",
                                tags="tfvar",
                                types="str")
    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_networking::vpc_peering_request",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    workflow.set_variable("timeout", 600)

    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        tf_runtime="tofu:1.13.11",
        resource_name=workflow.vpc_peering_name,
        resource_type="vpc_peering_request",
    )

    tf.include(
        keys=[
            "vpc_b_id",
            "vpc_b_cidr_block",
            "vpc_b_route_table_id",
            "vpc_a_id",
            "vpc_a_cidr_block",
            "vpc_a_account_id",
            "vpc_a_region",
            "vpc_peering_connection_id",
            "vpc_peering_status",
        ],
        values={
            "aws_default_region": workflow.aws_default_region,
            "name": workflow.vpc_peering_name,
            "vpc_peering_name": workflow.vpc_peering_name,
            "vpc_b_name": workflow.vpc_b_name,
            "labels": {
                "provider": "aws",
                "component": "vpc-peering-request",
            },
        },
    )
    tf.output(keys=[
        "vpc_b_id",
        "vpc_b_cidr_block",
        "vpc_b_route_table_id",
        "vpc_a_id",
        "vpc_a_cidr_block",
        "vpc_a_account_id",
        "vpc_a_region",
        "vpc_peering_connection_id",
        "vpc_peering_status",
    ])

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
