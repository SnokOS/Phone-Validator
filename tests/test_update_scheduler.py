from datetime import datetime, timedelta

from core.update_scheduler import should_check


def test_first_run():
    assert should_check(None) is True


def test_too_soon():
    last = (datetime.now() - timedelta(hours=1)).isoformat()
    assert should_check(last) is False


def test_after_24h():
    last = (datetime.now() - timedelta(hours=25)).isoformat()
    assert should_check(last) is True


def test_exactly_24h():
    now = datetime(2024, 6, 1, 12, 0, 0)
    last = (now - timedelta(hours=24)).isoformat()
    assert should_check(last, now=now) is True


def test_invalid_timestamp():
    assert should_check("not-a-date") is True
    assert should_check("") is True


def test_custom_interval():
    last = (datetime.now() - timedelta(hours=3)).isoformat()
    assert should_check(last, interval_hours=2) is True
    assert should_check(last, interval_hours=4) is False
