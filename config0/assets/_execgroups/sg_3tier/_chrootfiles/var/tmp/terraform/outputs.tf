output "bastion_sg_id" {
  description = "ID of the bastion security group"
  value       = aws_security_group.bastion.id
}

output "web_sg_id" {
  description = "ID of the web security group"
  value       = aws_security_group.web.id
}

output "api_sg_id" {
  description = "ID of the API security group"
  value       = aws_security_group.api.id
}

output "db_sg_id" {
  description = "ID of the database security group that accepts traffic from the API group"
  value       = aws_security_group.database.id
}
