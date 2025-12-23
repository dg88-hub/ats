provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "test_reports" {
  bucket = "enterpriseqa-test-reports-${var.environment}"
  
  tags = {
    Name        = "Test Reports"
    Environment = var.environment
  }
}

resource "aws_instance" "selenium_grid" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.medium"
  
  tags = {
    Name = "Selenium Grid Hub"
  }
}

variable "environment" {
  description = "Deployment environment (dev, qa, staging)"
  default     = "qa"
}
