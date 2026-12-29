locals {
  # The execute-api source ARN includes the account that owns the API.
  aws_account_id = data.aws_caller_identity.current.account_id
}
