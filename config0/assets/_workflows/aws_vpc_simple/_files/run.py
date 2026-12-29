"""
# Copyright (C) 2025 Gary Leong <gary@config0.com>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

from config0_publisher.terraform import TFConstructor


def run(wf):

    # Add default variables
    vpc_name = wf.required("vpc_name",
                           tags="tfvar,db",
                           types="str")

    # vpc_id is only used for "selectors"
    # e.g. you need to create the vpc before getting the id unless
    # using a selector to query the value after creation
    vpc_id = wf.optional("vpc_id", types="str", default="null")

    # if eks_cluster is specified, then add the correct tags to the vpc
    eks_cluster = wf.optional("eks_cluster",
                              types="str")

    # opt-in SSM interface endpoints (ssm/ssmmessages/ec2messages) for
    # no-public-IP SSM-managed hosts; default false leaves existing
    # consumers unchanged
    # we need to use string value for false b/c tfvar
    wf.optional("enable_ssm_endpoints",
                default="false",
                tags="tfvar",
                types="bool")

    # opt-in NAT gateway - NAT only where the user package needs public
    # package repositories; default false leaves existing consumers unchanged
    # we need to use string value for false b/c tfvar
    wf.optional("enable_nat_gateway",
                default="false",
                tags="tfvar",
                types="bool")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    # Add execgroup
    wf.add_execgroup("config0-hub:::aws_networking::vpc_simple",
                     "tf_execgroup")

    # Add subworkflow
    wf.add_subworkflow('config0-hub:::config0_core::tf_executor')
    wf.add_subworkflow('config0-hub:::aws_networking::aws_sg')

    # set variables
    _default_tags = {"vpc_name": vpc_name}

    vpc_tags = _default_tags.copy()
    public_subnet_tags = _default_tags.copy()
    private_subnet_tags = _default_tags.copy()

    # if eks_cluster is provided, we modify the configs
    # if we are using a vpc without a nat, the eks must be in public network
    # the internal lb must also be in public
    if wf.get_attr("eks_cluster"):
        vpc_tags[f"kubernetes.io/cluster/{eks_cluster}"] = "shared"
        public_subnet_tags["kubernetes.io/role/elb"] = "1"
        private_subnet_tags["kubernetes.io/role/internal-elb"] = "1"

    wf.set_variable("vpc_tags",
                    vpc_tags,
                    tags="tfvar",
                    types="dict")

    wf.set_variable("public_subnet_tags",
                    public_subnet_tags,
                    tags="tfvar",
                    types="dict")

    wf.set_variable("private_subnet_tags",
                    private_subnet_tags,
                    tags="tfvar",
                    types="dict")

    # The SSM interface endpoints' destroy can run past 600 s; 800 is the Lambda target's ceiling (2026-10-29).
    wf.vars.timeout = 800

    # use the terraform constructor (helper)
    tf = TFConstructor(workflow=wf,
                       execgroup_name=wf.execgroups.tf_execgroup.name,
                       provider="aws",
                       tf_runtime="tofu:1.13.11",
                       resource_name=vpc_name,
                       resource_type="vpc")

    tf.include(values={
        "aws_default_region": aws_default_region,
        "name": vpc_name,
        "vpc": vpc_name,
        "vpc_name": vpc_name
    })

    # Stamp region label so selector match.keys.region resolves this resource.
    # The canonical key is "region" (the short form used by selectors); the workflow
    # input arrives as "aws_default_region" — normalize here, authoring-side, so
    # config0_publisher stays provider-agnostic.
    tf.include(values={
        "labels": {
            "region": aws_default_region,
            "provider": "aws",
        }
    })

    # publish the info
    tf.output(keys=["aws_default_region",
                    "vpc_name",
                    "vpc_id"])

    # finalize the tf_executor
    wf.workflows.tf_executor.insert(display=True, **tf.get())

    ##################################
    # add security groups
    ##################################
    arguments = {"vpc_name": vpc_name,
                 "aws_default_region": aws_default_region}

    if wf.get_attr("vpc_id"):
        arguments["vpc_id"] = vpc_id

    if wf.get_attr("cloud_tags_hash"):
        arguments["cloud_tags_hash"] = wf.cloud_tags_hash

    inputargs = {
        "arguments": arguments,
        "automation_phase": "infrastructure",
        "human_description": f'Creating security groups for VPC {vpc_name}'
    }

    wf.workflows.aws_sg.insert(display=True, **inputargs)
