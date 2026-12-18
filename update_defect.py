from create_defect import table
from datetime import datetime, timezone
from botocore.exceptions import ClientError


def update_defect(defect_id, status):
    if not defect_id.strip():
        raise ValueError("Defect ID is required.")

    if status not in ["Open", "In Progress", "Resolved"]:
        raise ValueError("Invalid status.")

    try:
        response = table.update_item(
            Key={"defect_id": defect_id.strip()},
            UpdateExpression="SET #s = :status, updated_at = :time",
            ExpressionAttributeNames={
                "#s": "status"
            },
            ExpressionAttributeValues={
                ":status": status,
                ":time": datetime.now(timezone.utc).isoformat()
            },
            ConditionExpression="attribute_exists(defect_id)",
            ReturnValues="ALL_NEW"
        )

        return response["Attributes"]

    except ClientError as error:
        if error.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return None
        raise


if __name__ == "__main__":
    defect_id = input("Enter defect ID: ")
    status = input("Enter new status: ").strip()

    try:
        result = update_defect(defect_id, status)

        if result:
            print("Defect updated successfully.")
            print(result)
        else:
            print("Defect not found.")

    except ValueError as error:
        print(f"Error: {error}")