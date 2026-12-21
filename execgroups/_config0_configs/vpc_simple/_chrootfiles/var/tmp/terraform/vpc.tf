resource "aws_vpc" "main" {
  cidr_block           = "${var.base_cidr}.0.0/16"
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = merge(
    var.cloud_tags,
    var.vpc_tags,
    {
      Name    = var.vpc_name
      Product = "vpc"
    },
  )

  lifecycle {
    ignore_changes = [tags]
  }
}

resource "aws_internet_gateway" "this" {
  vpc_id = aws_vpc.main.id

  tags = merge(
    var.cloud_tags,
    var.vpc_tags,
    {
      Name    = "${var.vpc_name}-internet-gateway"
      Product = "internet-gateway"
    },
  )

  lifecycle {
    ignore_changes = [tags]
  }
}
