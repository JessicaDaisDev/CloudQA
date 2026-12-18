import boto3
from uuid import uuid4
from datetime import datetime, timezone

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://127.0.0.1:8000",
    region_name="us-east-1",
    aws_access_key_id="local",
    aws_secret_access_key="local"
)

table = dynamodb.Table("CloudQADefects")

def create_defect(title, description, severity):
    if not title.strip() or not description.strip():
        raise ValueError("Title and description are required.")

    if severity not in ["Low", "Medium", "High", "Critical"]:
        raise ValueError("Invalid severity.")

    timestamp = datetime.now(timezone.utc).isoformat()

    defect = {
        "defect_id": str(uuid4()),
        "title": title,
        "description": description,
        "severity": severity,
        "status": "Open",
        "created_at": timestamp,
        "updated_at": timestamp
    }

    table.put_item(Item=defect)

    return defect


if __name__ == "__main__":
    result = create_defect(
        "Login fails",
        "Valid credentials do not allow login.",
        "High"
    )

    print("Defect created successfully:")
    print(result)