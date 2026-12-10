import os
import boto3
from dotenv import load_dotenv
load_dotenv()

S3_BUCKET=os.getenv("s3_BUCKET")
AWS_REGION="ap-southeast-2"

s3_client=boto3.client(
    "s3",
    region_name=AWS_REGION
)
def upload_file_to_s3(file,filename):
    s3_client.upload_fileobj(
        file,
        S3_BUCKET,
        filename
    )
    return{
        "message":"s3 upload sucess",
        "filename":filename,
        "bucket":S3_BUCKET
    }