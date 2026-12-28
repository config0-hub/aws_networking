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

import os

from config0_publisher.terraform import TFConstructor


def run(workflowargs):

    # instantiate authoring workflow
    workflow = newWorkflow(workflowargs)

    # Add default variables
    workflow.parse.add_required(key="vpc_name",
                                tags="tfvar,db,resource",
                                types="str")

    workflow.parse.add_optional(key="vpc_id",
                                tags="tfvar,resource",
                                types="str",
                                default="null")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    # optional base for the security-group names; defaults to vpc_name below,
    # so existing callers (incl. aws_vpc_simple's subworkflow insert) see no change.
    # set it when a scenario owns its own groups inside a vpc that already
    # carries the vpc workflow's groups - aws group names are unique per vpc
    workflow.parse.add_optional(key="sg_name",
                                tags="tfvar,db,resource",
                                types="str")

    # Add execgroup
    workflow.add_execgroup("config0-hub:::aws_networking::sg_3tier")

    # Add subworkflow
    workflow.add_subworkflow('config0-hub:::config0_core::tf_executor')

    # Initialize
    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    # Resolve the VPC in this order's execution account, not by owner-wide name.
    # vpc_id defaults to the literal "null" (a truthy string), so guard on it too —
    # otherwise the lookup is skipped and the SG deploys against vpc_id="null".
    if not workflow.vpc_id or workflow.vpc_id == "null":
        vpc_id = workflow.get_resource(name=workflow.vpc_name,
                                       resource_type="vpc",
                                       provider="aws",
                                       match={"aws_account_id": os.environ["TARGET_AWS_ACCOUNT"]},
                                       must_exists=True,
                                       must_be_one=True)[0]["vpc_id"]

        # set variables
        workflow.set_variable("vpc_id", vpc_id,
                              tags="tfvar,resource",
                              types="str")

    if not workflow.get_attr("sg_name"):
        workflow.set_variable("sg_name", workflow.vpc_name,
                              tags="tfvar,db,resource",
                              types="str")

    workflow.set_variable("timeout", 600)

    # use the terraform constructor (helper)
    # but this is optional
    tf = TFConstructor(
        workflow=workflow,
        tf_runtime="tofu:1.13.11",
        execgroup_name=workflow.sg_3tier.name,
        provider="aws",
        resource_name=f"{workflow.sg_name}-security-groups",
        resource_type="security_group")

    tf.include(values={
        "aws_default_region": workflow.aws_default_region,
        "name": f"{workflow.sg_name}-security-groups",
        "sg_name": workflow.sg_name,
        "vpc_id": workflow.vpc_id,
        "vpc": workflow.vpc_name,
        "vpc_name": workflow.vpc_name
    })

    # publish the info
    tf.output(keys=["aws_default_region",
                    "vpc_name",
                    "sg_name",
                    "bastion_sg_id",
                    "web_sg_id",
                    "api_sg_id",
                    "db_sg_id",
                    "vpc_id"])

    # finalize the tf_executor
    workflow.tf_executor.insert(display=True,
                                **tf.get())

    return workflow.get_results()
