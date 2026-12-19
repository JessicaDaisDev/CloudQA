import pytest
import create_defect as create_module
import retrieve_defect as retrieve_module
import list_defects as list_module
import update_defect as update_module
import delete_defect as delete_module


def test_create_and_retrieve(test_table):
    created = create_module.create_defect(
        "Integration test defect",
        "Testing database integration.",
        "High"
    )

    retrieved = retrieve_module.retrieve_defect(
        created["defect_id"]
    )

    assert retrieved == created




def test_list_defects(test_table):
    assert list_module.list_defects() == []

    created = create_module.create_defect(
        "List test", "Testing defect listing.", "Low"
    )

    defects = list_module.list_defects()

    assert len(defects) == 1
    assert defects[0] == created


def test_update_defect(test_table):
    created = create_module.create_defect(
        "Update test", "Testing status updates.", "High"
    )

    updated = update_module.update_defect(
        created["defect_id"], "In Progress"
    )

    assert updated["status"] == "In Progress"
    assert updated["created_at"] == created["created_at"]
    assert updated["updated_at"] != created["updated_at"]

    retrieved = retrieve_module.retrieve_defect(
        created["defect_id"]
    )

    assert retrieved == updated


def test_delete_defect(test_table):
    created = create_module.create_defect(
        "Delete test", "Testing deletion.", "Medium"
    )

    defect_id = created["defect_id"]

    deleted = delete_module.delete_defect(defect_id)

    assert deleted == created
    assert retrieve_module.retrieve_defect(defect_id) is None




def test_missing_defect_operations(test_table):
    defect_id = "nonexistent-defect-id"

    assert retrieve_module.retrieve_defect(defect_id) is None
    assert update_module.update_defect(defect_id, "Resolved") is None
    assert delete_module.delete_defect(defect_id) is None

    assert list_module.list_defects() == []


def test_invalid_status_preserves_defect(test_table):
    created = create_module.create_defect(
        "Validation test", "Testing invalid status.", "High"
    )

    with pytest.raises(ValueError):
        update_module.update_defect(
            created["defect_id"], "Banana"
        )

    retrieved = retrieve_module.retrieve_defect(
        created["defect_id"]
    )

    assert retrieved == created
    