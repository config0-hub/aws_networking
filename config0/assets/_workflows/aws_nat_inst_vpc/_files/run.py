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


def run(wf):
    """Declare an Auto Scaling group for a NAT instance in a public subnet."""
    service_name = wf.required("service_name",
                               tags="tfvar",
                               types="str")

    wf.required("vpc_id",
                tags="tfvar",
                types="str")

    instance_types = wf.optional("instance_types",
                                 default="t3.nano,t3a.nano,t3.micro,t3a.micro,t3.small,t3a.small",
                                 types="str")

    # Use the first public subnet ID in sorted order.
    public_subnet_ids = wf.required("public_subnet_ids",
                                    types="str")

    # The default route belongs in the private route table.
    private_route_table_id = wf.required("private_route_table_id",
                                         types="str")

    ssh_key_name = wf.optional("ssh_key_name",
                               default="null",
                               types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup("config0-hub:::aws_networking::nat_inst_vpc",
                     "tf_execgroup")
    wf.add_subworkflow("config0-hub:::config0_core::tf_executor")

    wf.set_variable("instance_types",
                    wf.to_list(instance_types),
                    tags="tfvar",
                    types="list")

    if wf.get_attr("ssh_key_name"):
        wf.set_variable("ssh_key_name",
                        ssh_key_name,
                        tags="tfvar",
                        types="str")

    wf.vars.timeout = 600

    wf.set_variable("public_subnet_id",
                    sorted(wf.to_list(public_subnet_ids))[0],
                    tags="tfvar",
                    types="str")

    wf.set_variable("route_table_private_ids",
                    [private_route_table_id],
                    tags="tfvar",
                    types="list")

    # Record the group because it can replace the underlying instance.
    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=service_name,
        resource_type="asg"
    )

    tf.include(values={
        "aws_default_region": aws_default_region,
        "nat_instance_name": service_name,
    })

    tf.output(keys=["arn", "nat_instance_name"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
