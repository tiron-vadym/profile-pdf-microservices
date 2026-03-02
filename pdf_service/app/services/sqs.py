import base64
import json

import boto3
from ..core.config import settings

sqs_client = boto3.client(
    "sqs",
    endpoint_url="http://localstack:4566",
    region_name=settings.AWS_REGION,
    aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
)

def send_pdf_to_sqs(pdf_bytes: bytes, filename: str):
    response = sqs_client.get_queue_url(QueueName=settings.SQS_QUEUE_NAME)
    queue_url = response["QueueUrl"]
    print("Sending to queue:", queue_url)

    pdf_b64 = base64.b64encode(pdf_bytes).decode()

    sqs_client.send_message(
        QueueUrl=queue_url,
        MessageBody=json.dumps({"file_name": filename, "pdf_base64": pdf_b64}),
    )
    print(f"PDF {filename} sent to SQS.")
