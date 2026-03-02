#!/bin/bash
set -e

echo "Creating SQS queue..."
awslocal sqs create-queue --queue-name pdf-queue

echo "Creating S3 bucket..."
awslocal s3 mb s3://pdf-bucket