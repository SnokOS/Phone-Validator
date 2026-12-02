"""اختبارات فحص التحديثات — بدون شبكة."""

import io
import json
import urllib.error
from unittest.mock import patch

from core.updater import check_for_update


def _fake_response(payload):
    class _Resp(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    return _Resp(json.dumps(payload).encode())


def test_not_configured():
    assert check_for_update("USERNAME/repo", "1.0.0").status == "not_configured"


def test_no_releases():
    with patch(
        "urllib.request.urlopen", side_effect=urllib.error.HTTPError("url", 404, "NF", {}, None)
    ):
        assert check_for_update("real/repo", "1.0.0").status == "no_releases"


def test_api_error():
    with patch(
        "urllib.request.urlopen", side_effect=urllib.error.HTTPError("url", 500, "SE", {}, None)
    ):
        r = check_for_update("real/repo", "1.0.0")
        assert r.status == "api_error" and "500" in r.message


def test_network_error():
    with patch("urllib.request.urlopen", side_effect=urllib.error.URLError("no net")):
        assert check_for_update("real/repo", "1.0.0").status == "network_error"


def test_newer_available():
    payload = {"tag_name": "v1.1.0", "html_url": "https://x/y"}
    with patch("urllib.request.urlopen", return_value=_fake_response(payload)):
        r = check_for_update("real/repo", "1.0.0")
        assert r.status == "newer" and r.latest_version == "v1.1.0"


def test_current_is_latest():
    payload = {"tag_name": "v1.0.0", "html_url": "https://x/y"}
    with patch("urllib.request.urlopen", return_value=_fake_response(payload)):
        assert check_for_update("real/repo", "1.0.0").status == "current"


def test_empty_tag_name():
    payload = {"tag_name": "", "html_url": "https://x/y"}
    with patch("urllib.request.urlopen", return_value=_fake_response(payload)):
        assert check_for_update("real/repo", "1.0.0").status == "api_error"
