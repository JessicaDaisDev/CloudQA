import pytest
from uuid import uuid4
import create_defect as create_module
import retrieve_defect as retrieve_module
import list_defects as list_module
import update_defect as update_module
import delete_defect as delete_module


@pytest.fixture
def test_table(monkeypatch):
    table_name = f"CloudQATest-{uuid4().hex}"

    table = create_module.dynamodb.create_table(
        TableName=table_name,
        KeySchema=[
            {"AttributeName": "defect_id", "KeyType": "HASH"}
        ],
        AttributeDefinitions=[
            {"AttributeName": "defect_id", "AttributeType": "S"}
        ],
        BillingMode="PAY_PER_REQUEST"
    )

    try:
        table.wait_until_exists()

        monkeypatch.setattr(create_module, "table", table)
        monkeypatch.setattr(retrieve_module, "table", table)
        monkeypatch.setattr(list_module, "table", table)
        monkeypatch.setattr(update_module, "table", table)
        monkeypatch.setattr(delete_module, "table", table)

        yield table

    finally:
        table.delete()