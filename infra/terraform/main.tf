provider "aws" {
  region     = "ap-northeast-2"
  access_key = "AKIAHARDCODED"
  secret_key = "hardcoded-secret"
}

resource "aws_s3_bucket" "logs" {
  bucket = "benchmark-public-logs"
  acl    = "public-read"
}
