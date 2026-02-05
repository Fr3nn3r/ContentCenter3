from content_engine.utils.schema_loader import load_schema


def test_load_schema_linkedin_creator():
    schema = load_schema("LinkedInCreatorContrarian")
    assert schema["title"] == "LinkedInCreatorContrarian"


def test_load_schema_inventory():
    schema = load_schema("ContentInventory")
    assert schema["title"] == "ContentInventory"
