################################################################################
# DynamoDB (voluntarios). A chave de partida e volunteer_id, a unica que o
# servico grava como chave; a consulta por ngo_id e um scan com filtro.
################################################################################
module "dynamodb" {
  source = "git::https://github.com/alissonmota-am/iac-hackaton.git//modules/dynamodb?ref=modules-v1.0.0"

  table_name    = var.table_name
  hash_key      = var.table_hash_key
  hash_key_type = var.table_hash_key_type
}
