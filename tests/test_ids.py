from content_engine.utils.ids import batch_id, source_id_from_text, source_id_from_url


def test_source_id_is_deterministic():
    assert source_id_from_text("abc") == source_id_from_text("abc")
    assert source_id_from_url("https://example.com") == source_id_from_url("https://example.com")


def test_batch_id_format():
    value = batch_id()
    assert "-" in value
    ts, rand = value.split("-", 1)
    assert len(ts) == 14
    assert len(rand) == 8
