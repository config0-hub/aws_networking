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


def _get_lambda_arn(workflow):
    """Look up one Lambda invoke ARN by name, region and execution account."""
    _lookup = {
        "must_exists": True,
        "must_be_one": True,
        "resource_type": "aws_lambda",
        "name": workflow.lambda_name,
        "match": {
            "aws_default_region": workflow.aws_default_region,
            "aws_account_id": os.environ["TARGET_AWS_ACCOUNT"]
        }
    }

    return list(workflow.get_resource(**_lookup))[0]["invoke_arn"]


def run(workflowargs):
    """Route POST requests to a Lambda function in the execution account."""
    workflow = newWorkflow(workflowargs)

    workflow.parse.add_required(key="apigateway_name",
                                tags="tfvar,db",
                                types="str")

    workflow.parse.add_required(key="lambda_name",
                                tags="tfvar,db",
                                types="str")

    workflow.parse.add_optional(key="stage",
                                default="v1",
                                tags="tfvar",
                                types="str")

    workflow.parse.add_optional(key="aws_default_region",
                                default="eu-west-1",
                                tags="tfvar,db,resource,tf_exec_env",
                                types="str")

    workflow.add_execgroup(
        "config0-hub:::aws_networking::apigw_lambda-integ", "tf_execgroup")
    workflow.add_subworkflow('config0-hub:::config0_core::tf_executor')

    workflow.init_variables()
    workflow.init_execgroups()
    workflow.init_subworkflows()

    workflow.set_variable("lambda_invoke_arn",
                          _get_lambda_arn(workflow),
                          tags="tfvar",
                          types="str")

    workflow.set_variable("timeout", 600)

    tf = TFConstructor(
        workflow=workflow,
        execgroup_name=workflow.tf_execgroup.name,
        provider="aws",
        resource_name=workflow.apigateway_name,
        resource_type="apigateway_restapi_lambda"
    )

    tf.include(values={
        "aws_default_region": workflow.aws_default_region,
        "name": workflow.apigateway_name
    })

    tf.output(keys=["base_url", "arn"])

    workflow.tf_executor.insert(display=True, **tf.get())

    return workflow.get_results()
