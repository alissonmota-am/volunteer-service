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
  default_tags {
    tags = {
      Project     = "solidarytech"
      Service     = "volunteer-service"
      Environment = "dev"
    }
  }
}
