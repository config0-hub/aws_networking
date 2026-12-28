"""
# Copyright 2025 Gary Leong <gary@config0.com>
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


def run(workflowargs):
    """Declare an Auto Scaling group for a NAT instance in a public subnet."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="service_name",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_required(key="vpc_id",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="instance_types",
                                default="t3.nano,t3a.nano,t3.micro,t3a.micro,t3.small,t3a.small",
                                types="str")

    # Use the first public subnet ID in sorted order.
    workflow.parse.add_required(key="public_subnet_ids",
                                types="str")

    # The default route belongs in the private route table.
    workflow.parse.add_required(key="private_route_table_id",
                                types="str")

    workflow.parse.add_optional(key="ssh_key_name",
                                default="null",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup("config0-hub:::aws_networking::nat_inst_vpc",
                           "tf_execgroup")
    workflow.add_subworkflow("config0-hub:::config0_core::tf_executor")

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    workflow.set_variable("instance_types",
                          workflow.to_list(workflow.instance_types),
                          tags="tfvar",
                          types="list")

    if workflow.get_attr("ssh_key_name"):
        workflow.set_variable("ssh_key_name",
                              workflow.ssh_key_name,
                              tags="tfvar",
                              types="str")

    workflow.set_variable("timeout", 600)

    workflow.set_variable("public_subnet_id",
                          sorted(workflow.to_list(workflow.public_subnet_ids))[0],
                          tags="tfvar",
                          types="str")

    workflow.set_variable("route_table_private_ids",
                          [workflow.private_route_table_id],
                          tags="tfvar",
                          types="list")

    # Record the group because it can replace the underlying instance.
    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.service_name,
        resource_type="asg"
    )

    tf.include(values={
        "aws_default_region": workflow.aws_default_region,
        "nat_instance_name": workflow.service_name,
    })

    tf.output(keys=["arn", "nat_instance_name"])

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
