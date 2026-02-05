from content_engine.cli.repl import parse_run_args


def test_parse_run_args_url():
    parsed = parse_run_args(["https://example.com", "--platform", "linkedin"])
    assert parsed["url"] == "https://example.com"
    assert parsed["platform"] == "linkedin"


def test_parse_run_args_text():
    parsed = parse_run_args(["--text", "file.txt", "--platform", "linkedin"])
    assert parsed["text_path"] == "file.txt"
    assert parsed["platform"] == "linkedin"


def test_parse_run_args_pdf():
    parsed = parse_run_args(["--pdf", "file.pdf"])
    assert parsed["pdf_path"] == "file.pdf"
