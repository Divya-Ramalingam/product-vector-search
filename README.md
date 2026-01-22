# Product Vector Search

This project implements a **vector-based product search** using Python, MySQL, and TF-IDF embeddings.

---

## Project Overview

- Generate **500 fake product names** (electronics, fashion, groceries) with edge cases.
- Generate **vector embeddings** for each product using TF-IDF.
- Store products and vectors in **MySQL**.
- Perform **vector similarity search** (cosine similarity) via a Python function.
- Provide a **Lambda-ready function** to search products by name.
- Optional: Terraform scripts for AWS deployment.

---

## Project Structure

product-vector-search/
├── generate_products.py # Generates products CSV
├── embed_products.py # Generates embeddings and inserts into MySQL
├── lambda_handler.py # Lambda function for product search
├── search_products_local.py # Test search locally
├── products.csv # Generated products
├── README.md # This file


---

## How to Run Locally

1. Activate virtual environment:

```powershell
cd product-vector-search
venv\Scripts\activate


## Terraform (Optional)

Terraform scripts are provided to provision:
- S3 bucket for CSV storage
- RDS MySQL instance
- Lambda function with IAM role

Due to AWS account limitations, these scripts were not applied, but they are production-ready and can be deployed using:

terraform init
terraform apply
