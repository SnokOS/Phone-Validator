"""منطق جدولة فحص التحديثات."""

from datetime import datetime, timedelta

DEFAULT_INTERVAL_HOURS = 24


def should_check(
    last_check_iso: str | None,
    interval_hours: int = DEFAULT_INTERVAL_HOURS,
    now: datetime | None = None,
) -> bool:
    if not last_check_iso:
        return True
    try:
        last = datetime.fromisoformat(last_check_iso)
    except (ValueError, TypeError):
        return True
    now = now or datetime.now()
    return (now - last) >= timedelta(hours=interval_hours)
