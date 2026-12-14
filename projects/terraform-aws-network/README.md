# Terraform AWS isolated network

Provision a VPC, two isolated subnets across availability zones, route table associations and a deny-by-default security group. No NAT gateway, public IP, internet gateway or compute instance is created.

```mermaid
flowchart TD
 VPC --> AZ1[Private subnet AZ 1]
 VPC --> AZ2[Private subnet AZ 2]
 AZ1 --> RT[Local-only route table]
 AZ2 --> RT
```

## Workflow
Install Terraform 1.6+ and configure short-lived AWS credentials in a sandbox account.

```sh
terraform init
terraform fmt
terraform validate
terraform plan -out=network.tfplan
terraform apply network.tfplan
terraform output
terraform destroy
```

Review the plan before applying. Do not use production credentials. Local state is appropriate only for this single-user lab; use encrypted remote state and locking for team workflows. The isolated subnets cannot reach the internet; add private endpoints or controlled egress when workloads require it. No live AWS deployment is claimed.

## Interview discussion
Explain subnet CIDR allocation, route tables versus security groups, availability-zone isolation, state locking, drift detection and why a saved plan is useful.
