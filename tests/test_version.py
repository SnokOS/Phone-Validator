from version import is_newer, parse_version


def test_parse_full():
    assert parse_version("v1.2.3") == (1, 2, 3)


def test_parse_no_v():
    assert parse_version("1.2.3") == (1, 2, 3)


def test_parse_short():
    assert parse_version("1.2") == (1, 2, 0)


def test_parse_beta():
    assert parse_version("v1.2.3-beta") == (1, 2, 3)


def test_parse_garbage():
    assert parse_version("abc") == (0, 0, 0)
    assert parse_version("") == (0, 0, 0)


def test_newer():
    assert is_newer("v1.0.1", "1.0.0") is True
    assert is_newer("v1.0.0", "1.0.0") is False


def test_newer_diff_lengths():
    assert is_newer("v1.0.0.1", "1.0.0") is False
