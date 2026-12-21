output "arn" {
  description = "ARN of the Auto Scaling group that manages the NAT instance"
  value       = aws_autoscaling_group.default.arn
}
