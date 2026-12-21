variable "stage" {
  description = "Stage name for the REST API deployment"
  type        = string
  default     = "v1"
}

variable "resource_name" {
  description = "Name of the greedy path parameter and suffix of base_url"
  type        = string
  default     = "codebuild"
}

variable "lambda_invoke_arn" {
  description = "Lambda invoke ARN for both POST integrations"
  type        = string
}

variable "lambda_name" {
  description = "The name of the Lambda function"
  type        = string
}

variable "apigateway_name" {
  description = "The name for the API Gateway"
  type        = string
  default     = "api-test"
}

variable "aws_default_region" {
  description = "AWS region for the provider"
  type        = string
  default     = "eu-west-1"
}

variable "cloud_tags" {
  description = "Default tags for AWS resources that support tagging"
  type        = map(string)
  default     = {}
}
