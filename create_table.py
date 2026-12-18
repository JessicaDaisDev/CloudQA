import boto3

client = boto3.client(
    "dynamodb",
    endpoint_url="http://127.0.0.1:8000",
    region_name="us-east-1",
    aws_access_key_id="local",
    aws_secret_access_key="local"
)

table_name = "CloudQADefects"

if table_name not in client.list_tables()["TableNames"]:
    client.create_table(
        TableName=table_name,
        KeySchema=[
            {
                "AttributeName": "defect_id",
                "KeyType": "HASH"
            }
        ],
        AttributeDefinitions=[
            {
                "AttributeName": "defect_id",
                "AttributeType": "S"
            }
        ],
        BillingMode="PAY_PER_REQUEST"
    )

    client.get_waiter("table_exists").wait(
        TableName=table_name
    )

    print("PASS: CloudQADefects table created.")

else:
    print("PASS: CloudQADefects table already exists.")