import pytest
from create_defect import create_defect
from retrieve_defect import retrieve_defect


def test_invalid_severity():
    with pytest.raises(ValueError, match="Invalid severity"):
        create_defect(
            "Test defect",
            "Testing severity validation",
            "Banana"
        )



@pytest.mark.parametrize("title, description", [
    ("", "Valid description"),
    ("Valid title", ""),
    ("   ", "Valid description"),
    ("Valid title", "   ")
])
def test_missing_required_fields(title, description):
    with pytest.raises(ValueError):
        create_defect(title, description, "High")


@pytest.mark.parametrize("defect_id", ["", "   "])
def test_blank_defect_id(defect_id):
    with pytest.raises(ValueError, match="Defect ID is required"):
        retrieve_defect(defect_id)