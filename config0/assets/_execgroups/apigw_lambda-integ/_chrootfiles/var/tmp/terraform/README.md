# AWS API Gateway Lambda Integration

This module defines a regional REST API with two POST methods. The root and greedy paths each have a POST proxy integration pointing to the same Lambda function. Both methods set authorization to `NONE`.

## Usage

```hcl
module "api_gateway" {
  source = "./path/to/module"

  lambda_invoke_arn  = aws_lambda_function.example.invoke_arn
  lambda_name        = aws_lambda_function.example.function_name
  apigateway_name    = "my-api-gateway"
  resource_name      = "api"
  stage              = "v1"
  aws_default_region = "us-west-2"

  cloud_tags = {
    Environment = "Production"
    Project     = "MyProject"
  }
}
```

## Input Variables

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| `lambda_invoke_arn` | Lambda invoke ARN for the proxy integrations | `string` | n/a | yes |
| `lambda_name` | The name of the Lambda function | `string` | n/a | yes |
| `apigateway_name` | The name for the API Gateway | `string` | `"api-test"` | no |
| `resource_name` | Name of the greedy path parameter | `string` | `"codebuild"` | no |
| `stage` | The deployment stage for the API Gateway | `string` | `"v1"` | no |
| `aws_default_region` | The AWS region where resources will be created | `string` | `"eu-west-1"` | no |
| `cloud_tags` | Default tags for AWS resources that support tagging | `map(string)` | `{}` | no |

## Outputs

| Name | Description |
|------|-------------|
| `base_url` | Stage URL with `resource_name` appended |
| `arn` | The execution ARN of the API Gateway |

## Requirements

- OpenTofu or Terraform `>= 1.1.0`
- AWS provider `~> 5.0`

## License

Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
