provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "products_csv" {
  bucket = "product-vector-search-csv-bucket"
}

resource "aws_db_instance" "mysql" {
  allocated_storage    = 20
  engine               = "mysql"
  engine_version       = "8.0"
  instance_class       = "db.t3.micro"
  username             = "admin"
  password             = "password123"
  db_name              = "products"
  skip_final_snapshot  = true
}

resource "aws_lambda_function" "search_products" {
  function_name = "search_products"
  runtime       = "python3.13"
  handler       = "lambda_handler.lambda_handler"
  filename      = "../lambda_package.zip"
  role          = aws_iam_role.lambda_role.arn
}
