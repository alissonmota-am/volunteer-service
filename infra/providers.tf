terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
  }
  # A key e informada no init: terraform init -backend-config="key=volunteer-service/dev/terraform.tfstate"
  backend "s3" {
    bucket       = "solidarytech-terraform-state-344258592914"
    region       = "us-east-1"
    key          = "placeholder"
    use_lockfile = true
  }
}

provider "aws" {
  region = var.aws_region
  # Tags obrigatorias em todos os recursos do servico (CostCenter = nome do servico)
  default_tags {
    tags = {
      Project     = "solidarytech"
      Environment = var.environment
      CostCenter  = "volunteer-service"
      Service     = "volunteer-service"
      ManagedBy   = "terraform"
    }
  }
}
