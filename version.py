"""version.py — مصدر واحد للحقيقة: الإصدار ومستودع GitHub."""

__version__ = "1.0.0"
GITHUB_REPO = "USERNAME/phone-validator"


def parse_version(v: str) -> tuple[int, int, int]:
    v = (v or "").strip().lstrip("vV")
    if not v:
        return (0, 0, 0)
    core = v.split("-")[0].split(".")[:3]
    parts = []
    for p in core:
        try:
            parts.append(int(p))
        except ValueError:
            parts.append(0)
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts)


def is_newer(latest: str, current: str = __version__) -> bool:
    return parse_version(latest) > parse_version(current)
