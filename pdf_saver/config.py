import os

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

SQS_QUEUE_NAME = os.getenv("SQS_QUEUE_NAME")
S3_BUCKET = os.getenv("S3_BUCKET")

LOCALSTACK_ENDPOINT = "http://localstack:4566"
