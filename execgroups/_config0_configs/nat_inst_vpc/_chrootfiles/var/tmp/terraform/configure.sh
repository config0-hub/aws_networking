#!/bin/bash -x

export INSTANCE_ID="$(ec2-metadata -i | cut -d' ' -f2)"
export AVAIL_ZONE="$(ec2-metadata -z | cut -d' ' -f2)"
export AWS_DEFAULT_REGION="$(ec2-metadata -z  | sed 's/placement: \(.*\).$/\1/')"
aws ec2 modify-instance-attribute --no-source-dest-check --instance-id $INSTANCE_ID --region $AWS_DEFAULT_REGION

sysctl -q -w net.ipv4.ip_forward=1
yum install iptables-services -y
systemctl enable iptables
systemctl start iptables
# Amazon Linux 2023 names the primary interface by its slot (ens5, enX0),
# not eth0: masquerade out of the interface that holds the default route.
/sbin/iptables -t nat -A POSTROUTING -o "$(ip route show default | awk '{print $5; exit}')" -j MASQUERADE
/sbin/iptables -F FORWARD
service iptables save

aws ec2 create-route --route-table-id "${route_table_id}" --destination-cidr-block 0.0.0.0/0 --instance-id $INSTANCE_ID --region $AWS_DEFAULT_REGION > /dev/null 2>&1 || aws ec2 replace-route --route-table-id "${route_table_id}" --destination-cidr-block 0.0.0.0/0 --instance-id $INSTANCE_ID --region $AWS_DEFAULT_REGION
