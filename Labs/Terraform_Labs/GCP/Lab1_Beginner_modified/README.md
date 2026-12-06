# Terraform Beginner Lab (GCP): My Modified Version

This lab uses Terraform to create, update and destroy a Compute Engine VM and a Cloud Storage bucket on Google Cloud. It's based on the course's `Lab1_Beginner`.

## What I changed

| Original lab | My version |
|---|---|
| All values hardcoded in `main.tf` | Inputs declared in `variables.tf`, values set in `terraform.tfvars` |
| No outputs | `outputs.tf` prints the VM name, zone, internal IP and bucket URL |
| `f1-micro` machine type (legacy) | `e2-micro` (current free-tier type) |
| `debian-11` image | `debian-12` |
| Changing the machine type fails on a running VM | Added `allow_stopping_for_update = true` |
| Example bucket name | A globally unique bucket name |

Moving the values into variables didn't change the real infrastructure: after the refactor, `terraform plan` reported **"No changes. Your infrastructure matches the configuration."**

## Files

| File | Purpose |
|---|---|
| `main.tf` | Provider, VM and bucket resources |
| `variables.tf` | Input variables with defaults |
| `terraform.tfvars` | My project ID and bucket name |
| `outputs.tf` | Values printed after `terraform apply` |
| `.gitignore` | Keeps `.terraform/` and state files out of Git |

## Prerequisites

- A GCP project with billing enabled
- Google Cloud CLI installed
- Terraform installed (`brew tap hashicorp/tap && brew install hashicorp/tap/terraform` on Mac)

## Setup

```bash
gcloud config set project YOUR_PROJECT_ID
gcloud services enable compute.googleapis.com storage.googleapis.com
gcloud auth application-default login
```

Then edit `terraform.tfvars` with your own project ID and a globally unique bucket name.

## How to run

```bash
terraform init      # download the Google provider
terraform plan      # preview changes
terraform apply     # create the VM and bucket (type yes)
terraform destroy   # delete everything (type yes)
```

## Successful run

**VM created** in Compute Engine:

![VM](images/vm.png)

**Bucket created** in Cloud Storage:

![Bucket](images/bucket.png)

**Outputs** after applying the modified code. Terraform added the four outputs with `0 added, 0 changed, 0 destroyed`, so the refactor didn't change any real infrastructure:

![Outputs](images/outputs.png)

**Cleanup:** `terraform destroy` removed both resources at the end of the lab.