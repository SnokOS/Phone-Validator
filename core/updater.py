"""منطق فحص التحديثات من GitHub."""

import json
import urllib.error
import urllib.request
from dataclasses import dataclass

from version import is_newer


@dataclass
class UpdateCheckResult:
    status: str
    current_version: str
    latest_version: str | None = None
    html_url: str | None = None
    message: str = ""


def check_for_update(repo: str, current_version: str, timeout: float = 5.0) -> UpdateCheckResult:
    if not repo or "USERNAME" in repo:
        return UpdateCheckResult(
            "not_configured", current_version, message="لم يتم تكوين GITHUB_REPO في version.py"
        )
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    req = urllib.request.Request(url, headers={"User-Agent": f"phone-validator/{current_version}"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return UpdateCheckResult(
                "no_releases", current_version, message="لا توجد إصدارات منشورة بعد"
            )
        return UpdateCheckResult("api_error", current_version, message=f"GitHub API: HTTP {e.code}")
    except Exception as e:
        return UpdateCheckResult(
            "network_error", current_version, message=f"تعذّر الاتصال: {type(e).__name__}"
        )
    latest = (data.get("tag_name") or "").strip()
    if not latest:
        return UpdateCheckResult(
            "api_error", current_version, message="آخر إصدار لا يحتوي tag_name"
        )
    if is_newer(latest, current_version):
        return UpdateCheckResult(
            "newer",
            current_version,
            latest,
            data.get("html_url", ""),
            f"إصدار جديد متوفر: {latest}",
        )
    return UpdateCheckResult(
        "current", current_version, latest, message=f"لديك أحدث إصدار ({current_version})"
    )
