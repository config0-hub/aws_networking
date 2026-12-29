# AWS 3-Tier Security Groups

## Description
The workflow creates bastion, web, API and database security groups. Supply `vpc_id` or let the workflow find the VPC by name in the execution account.

The Config0 resource is recorded as `<sg_name>-security-groups` and the four AWS groups are named `<sg_name>-bastion`, `<sg_name>-web`, `<sg_name>-api`, and `<sg_name>-database`. `sg_name` defaults to `vpc_name`, so with no `sg_name` the names are `<vpc_name>-security-groups` and `<vpc_name>-bastion|web|api|database`.

### Owning your own security groups in a VPC that already has some
The `aws_vpc_simple` workflow already creates one set of groups using the VPC name. AWS requires unique group names within a VPC. To create a separate set in a shared VPC, supply a different `sg_name`:

```yaml
workflows:
  my_sg:
    workflow: config0-hub:::aws_networking::aws_sg
    arguments:
      vpc_name: shared-vpc
      sg_name: my-project
```

This records the resource `my-project-security-groups` and creates the groups `my-project-bastion|web|api|database` next to the VPC's `shared-vpc-*` groups. `vpc_name` stays required: it locates the VPC (when `vpc_id` is not given) and stays on the record.

## Variables

### Required variables

| Name | Description | Default |
|------|-------------|---------|
| vpc_name | VPC name | &nbsp; |

### Optional variables

| Name | Description | Default |
|------|-------------|---------|
| vpc_id | VPC ID | `null` |
| aws_default_region | AWS region | `eu-west-1` |
| sg_name | Base for the resource name and the four security-group names (`<sg_name>-security-groups`, `<sg_name>-bastion\|web\|api\|database`). Set it when the VPC already carries another set of these groups. | `vpc_name` |

## Dependencies

### Subworkflows
- [config0-hub:::config0_core::tf_executor](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/stacks/config0-hub/tf_executor/default)

### Execgroups
- [config0-hub:::aws_networking::sg_3tier](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/exec/groups/config0-hub/aws_networking/sg_3tier/default)

### Scripts
- [config0-hub:::terraform::resource_wrapper](http://config0.http.redirects.s3-website-us-east-1.amazonaws.com/assets/scripts/config0-hub/terraform/resource_wrapper/default)

## License
<pre>
Copyright (C) 2025 Gary Leong <gary@config0.com>

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, version 3 of the License.
</pre>
