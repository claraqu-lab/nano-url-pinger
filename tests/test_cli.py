from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_3d62da():
    raw = [" echo ", "beacon\n", "  ", "foxtrot"]
    assert process_data(raw) == ["echo", "beacon", "foxtrot"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
