output "table_name" {
  description = "Nome da tabela DynamoDB (AWS_DYNAMODB_TABLE)"
  value       = module.dynamodb.table_name
}

output "table_arn" {
  description = "ARN da tabela DynamoDB"
  value       = module.dynamodb.table_arn
}
