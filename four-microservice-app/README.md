# Four Microservice Application

This project contains a simple four-service app with:
- gateway
- auth
- user
- order

## Structure
- `gateway/` - API gateway service
- `auth/` - authentication microservice
- `user/` - user microservice
- `order/` - order microservice
- `k8s/` - Kubernetes deployment manifests
- `terraform/` - Terraform files for EKS cluster provisioning
- `Jenkinsfile` in each service folder for CI/CD

## Local run
```bash
docker compose up --build
```

## Kubernetes deployment
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/auth-deployment.yaml
kubectl apply -f k8s/user-deployment.yaml
kubectl apply -f k8s/order-deployment.yaml
kubectl apply -f k8s/gateway-deployment.yaml
```

## Terraform
```bash
cd terraform
terraform init
terraform plan
terraform apply
```

## Jenkins integration
Each service has its own Jenkinsfile. In Jenkins, create a pipeline job for each service and point it to the corresponding folder.

Use a Docker registry credential named `dockerhub-creds` and ensure `kubectl` is configured in the Jenkins agent.
