# Request VPC peering from account B

The default provider creates VPC-B and manages its main route table. The `aws.peer` provider uses short-lived `_PEER` credentials to look up VPC-A. The request checks the peer account ID and leaves acceptance to account A.
