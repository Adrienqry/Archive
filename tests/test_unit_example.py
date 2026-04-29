from app import is_valid_item


def test_is_valid_item():
    assert is_valid_item("Apple") is True
    assert is_valid_item("") is False
    assert is_valid_item("   ") is False
    assert is_valid_item(None) is False