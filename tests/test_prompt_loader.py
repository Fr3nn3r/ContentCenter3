from context_builder.utils.prompt_loader import load_prompt


def test_load_prompt_returns_config_and_messages():
    prompt = load_prompt(
        "extractors/tier1_content_extraction",
        title="Test",
        speakers="Test",
        url="x",
        duration_minutes=1,
        transcript="hello",
        context="",
    )
    assert "name" in prompt.config
    assert prompt.config["name"] == "tier1_content_extraction"
    assert isinstance(prompt.messages, list)
    assert prompt.messages[0]["role"] in {"system", "user"}
