variable "aws_region" {
  description = "Regiao AWS"
  type        = string
}

# Tabela de voluntarios
variable "table_name" {
  description = "Nome da tabela DynamoDB de voluntarios"
  type        = string
}

variable "table_hash_key" {
  description = "Nome da partition key da tabela"
  type        = string
}

variable "table_hash_key_type" {
  description = "Tipo da partition key (S, N, B)"
  type        = string
}

variable "environment" {
  description = "Valor da tag obrigatoria Environment (em minusculo)"
  type        = string
  default     = "production"

  validation {
    condition     = contains(["production", "staging", "development"], var.environment)
    error_message = "environment deve ser production, staging ou development."
  }
}
