import json
import time
import base64
import boto3
from botocore.exceptions import ClientError

from config import (
    AWS_REGION,
    S3_BUCKET,
    LOCALSTACK_ENDPOINT,
    SQS_QUEUE_NAME,
)

sqs = boto3.client(
    "sqs",
    endpoint_url=LOCALSTACK_ENDPOINT,
    region_name=AWS_REGION,
)

s3 = boto3.client(
    "s3",
    endpoint_url=LOCALSTACK_ENDPOINT,
    region_name=AWS_REGION,
)


def wait_for_queue():
    print("Waiting for SQS queue to be ready...")

    while True:
        try:
            queue_name = SQS_QUEUE_NAME
            response = sqs.get_queue_url(QueueName=queue_name)
            queue_url = response["QueueUrl"]
            print("Polling queue at:", queue_url)
            print("Queue is ready.")
            return response["QueueUrl"]
        except ClientError:
            print("Queue not ready yet... retrying in 2 seconds")
            time.sleep(2)


def process_message(message):
    body = json.loads(message["Body"])
    pdf_bytes = base64.b64decode(body["pdf_base64"])
    file_name = body["file_name"]

    print(f"Uploading {file_name} to S3...")
    try:
        s3.head_bucket(Bucket=S3_BUCKET)
    except ClientError:
        print(f"Bucket {S3_BUCKET} not found. Creating...")
        s3.create_bucket(Bucket=S3_BUCKET)

    s3.put_object(Bucket=S3_BUCKET, Key=file_name, Body=pdf_bytes, ContentType="application/pdf")
    print("Upload complete.")

def poll_sqs():
    queue_url = wait_for_queue()
    print("Polling SQS...")
    while True:
        resp = sqs.receive_message(QueueUrl=queue_url, MaxNumberOfMessages=1, WaitTimeSeconds=5)
        for msg in resp.get("Messages", []):
            try:
                process_message(msg)
                sqs.delete_message(QueueUrl=queue_url, ReceiptHandle=msg["ReceiptHandle"])
            except Exception as e:
                print(f"Error: {e}")
        time.sleep(1)

if __name__ == "__main__":
    poll_sqs()
