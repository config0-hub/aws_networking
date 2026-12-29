output "base_url" {
  description = "Stage URL with resource_name appended"
  value       = "${aws_api_gateway_deployment.default.invoke_url}/${var.resource_name}"
}

output "arn" {
  description = "Execution ARN of the REST API"
  value       = aws_api_gateway_rest_api.default.execution_arn
}
