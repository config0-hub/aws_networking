locals {
  # A caller-supplied Name tag takes precedence over the service name.
  common_tags = merge(
    {
      Name = "${var.service_name}-nat-inst"
    },
    var.cloud_tags,
  )
}
