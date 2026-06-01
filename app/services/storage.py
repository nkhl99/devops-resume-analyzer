import os
import boto3

S3_ENDPOINT = os.getenv(
    "S3_ENDPOINT",
    "http://localhost:4566"
)

AWS_ACCESS_KEY = os.getenv(
    "AWS_ACCESS_KEY",
    "test"
)

AWS_SECRET_KEY = os.getenv(
    "AWS_SECRET_KEY",
    "test"
)

AWS_REGION = os.getenv(
    "AWS_REGION",
    "us-east-1"
)

BUCKET_NAME = os.getenv(
    "BUCKET_NAME",
    "resume-analyzer"
)

s3_client = boto3.client(
    "s3",
    endpoint_url=S3_ENDPOINT,
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=AWS_REGION
)


def upload_file(local_path, object_name):

    s3_client.upload_file(
        local_path,
        BUCKET_NAME,
        object_name
    )

    return object_name


def download_file(object_name, local_path):

    s3_client.download_file(
        BUCKET_NAME,
        object_name,
        local_path
    )

    return local_path

def create_bucket_if_not_exists():

    existing_buckets = s3_client.list_buckets()

    bucket_names = [
        bucket["Name"]
        for bucket in existing_buckets["Buckets"]
    ]

    if BUCKET_NAME not in bucket_names:

        s3_client.create_bucket(
            Bucket=BUCKET_NAME
        )

        print(f"Bucket created: {BUCKET_NAME}")

    else:
        print(f"Bucket already exists: {BUCKET_NAME}")