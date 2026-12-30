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


def _get_lambda_arn(wf):
    """Look up one Lambda invoke ARN by name, region and execution account."""
    _lookup = {
        "must_exists": True,
        "must_be_one": True,
        "resource_type": "aws_lambda",
        "name": wf.vars.lambda_name,
        "match": {
            "aws_default_region": wf.vars.aws_default_region,
            "aws_account_id": os.environ["TARGET_AWS_ACCOUNT"]
        }
    }

    return list(wf.get_resource(**_lookup))[0]["invoke_arn"]


def run(wf):
    """Route POST requests to a Lambda function in the execution account."""
    apigateway_name = wf.required("apigateway_name",
                                  tags="tfvar,db",
                                  types="str")

    wf.required("lambda_name",
                tags="tfvar,db",
                types="str")

    wf.optional("stage",
                default="v1",
                tags="tfvar",
                types="str")

    aws_default_region = wf.optional("aws_default_region",
                                     default="eu-west-1",
                                     tags="tfvar,db,resource,tf_exec_env",
                                     types="str")

    wf.add_execgroup(
        "config0-hub:::aws_networking::apigw_lambda-integ", "tf_execgroup")
    wf.add_subworkflow('config0-hub:::config0_core::tf_executor')

    wf.set_variable("lambda_invoke_arn",
                    _get_lambda_arn(wf),
                    tags="tfvar",
                    types="str")

    wf.vars.timeout = 600

    tf = TFConstructor(
        workflow=wf,
        execgroup_name=wf.execgroups.tf_execgroup.name,
        provider="aws",
        resource_name=apigateway_name,
        resource_type="apigateway_restapi_lambda"
    )

    tf.include(values={
        "aws_default_region": aws_default_region,
        "name": apigateway_name
    })

    tf.output(keys=["base_url", "arn"])

    wf.workflows.tf_executor.insert(display=True, **tf.get())
