# Enterprise Platform Reference Structure

This repository demonstrates an enterprise-style layout for:
- four microservices
- Terraform-based infrastructure
- Kubernetes deployment
- Jenkins-based CI/CD

## Repository layout
- `infrastructure/` - Terraform for EKS, VPC, networking, and shared platform resources
- `platform/` - Kubernetes manifests, Helm charts, and shared platform configurations
- `services/` - service-specific code, Dockerfiles, and Jenkinsfiles
