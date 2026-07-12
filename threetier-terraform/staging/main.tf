terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

module "eks" {
  source = "../modules/eks"

  aws_region          = var.aws_region
  cluster_name        = var.cluster_name
  environment         = "staging"
  vpc_cidr            = var.vpc_cidr
  private_subnet_cidrs = var.private_subnet_cidrs
  public_subnet_cidrs  = var.public_subnet_cidrs
  node_instance_type  = var.node_instance_type
  desired_capacity    = var.desired_capacity
  kubernetes_version  = var.kubernetes_version

  tags = {
    Project     = "robot-shop"
    Environment = "staging"
    ManagedBy   = "terraform"
  }
}
