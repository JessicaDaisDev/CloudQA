import boto3
from botocore.exceptions import BotoCoreError, ClientError

client = boto3.client(
    "dynamodb",
    endpoint_url="http://127.0.0.1:8000",
    region_name="us-east-1",
    aws_access_key_id="local",
    aws_secret_access_key="local"
)

try:
    response = client.list_tables()

    print("PASS: Successfully connected to DynamoDB Local.")
    print("Available tables:", response["TableNames"])

except (BotoCoreError, ClientError) as error:
    print("FAIL: Unable to connect to DynamoDB Local.")
    print(error)
    raise SystemExit(1)