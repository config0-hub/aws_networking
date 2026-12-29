data "aws_availability_zones" "available" {
  state = "available"
}

locals {
  # The VPC and every subnet share the first two octets.
  base_cidr      = var.base_cidr
  num_of_subnets = var.num_of_subnets
  azs            = slice(data.aws_availability_zones.available.names, 0, local.num_of_subnets)

  # Each zone gets a public /24 starting at .101 and a private /24 starting at .201.
  public_subnets = {
    for i, az in local.azs :
    az => "${local.base_cidr}.${100 + i + 1}.0/24"
  }

  private_subnets = {
    for i, az in local.azs :
    az => "${local.base_cidr}.${200 + i + 1}.0/24"
  }
}
