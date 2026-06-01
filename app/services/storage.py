import boto3

s3_client = boto3.client(
    "s3",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

BUCKET_NAME = "resume-analyzer"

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