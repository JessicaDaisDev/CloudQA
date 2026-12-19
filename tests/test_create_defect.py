from unittest.mock import Mock
from create_defect import create_defect, table


def test_create_defect_defaults(monkeypatch):
    mock_put_item = Mock()
    monkeypatch.setattr(table, "put_item", mock_put_item)

    defect = create_defect(
        "Test login issue",
        "Login button is unresponsive.",
        "High"
    )

    assert defect["title"] == "Test login issue"
    assert defect["severity"] == "High"
    assert defect["status"] == "Open"
    assert defect["defect_id"]
    assert defect["created_at"] == defect["updated_at"]

    mock_put_item.assert_called_once_with(Item=defect)