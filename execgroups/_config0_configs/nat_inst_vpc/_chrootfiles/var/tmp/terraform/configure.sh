#!/bin/bash -x

set -euo pipefail

INSTANCE_ID=$(ec2-metadata -i | cut -d' ' -f2)
AWS_DEFAULT_REGION=$(ec2-metadata -z | sed 's/placement: \(.*\).$/\1/')
aws ec2 modify-instance-attribute --no-source-dest-check --instance-id "$INSTANCE_ID" --region "$AWS_DEFAULT_REGION"

echo net.ipv4.ip_forward=1 > /etc/sysctl.d/90-nat.conf
sysctl -q -w net.ipv4.ip_forward=1

# AL2023 has neither iptables nor nft. On a nano, yum exhausts RAM and
# zram reading the repository metadata. Use the root volume for this install.
(
    swap_file=$(mktemp /opt/nat/swap.XXXXXX)
    trap 'rm -f "$swap_file"' EXIT
    fallocate -l 2G "$swap_file"
    mkswap "$swap_file"
    swapon --priority 32767 "$swap_file"
    trap 'swapoff "$swap_file"; rm -f "$swap_file"' EXIT
    yum install iptables-services -y
)

systemctl enable iptables
systemctl start iptables
# Amazon Linux 2023 names the primary interface by its slot (ens5, enX0),
# not eth0: masquerade out of the interface that holds the default route.
interface=$(ip route show default | awk '{print $5; exit}')
/sbin/iptables -t nat -A POSTROUTING -o "$interface" -j MASQUERADE
/sbin/iptables -F FORWARD
/sbin/iptables-save > /etc/sysconfig/iptables

aws ec2 create-route --route-table-id "${route_table_id}" --destination-cidr-block 0.0.0.0/0 --instance-id "$INSTANCE_ID" --region "$AWS_DEFAULT_REGION" > /dev/null 2>&1 || aws ec2 replace-route --route-table-id "${route_table_id}" --destination-cidr-block 0.0.0.0/0 --instance-id "$INSTANCE_ID" --region "$AWS_DEFAULT_REGION"
