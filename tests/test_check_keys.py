"""check_keys.py with mocked HTTP: no keys and no network needed."""

import io

import check_keys as ck
import pytest

FAKE_KEY = "FAKE-test-key-not-real-000000000000000"


def google_error(code, status, reason, message, service="chromeuxreport.googleapis.com"):
    """The shape Google's APIs return (captured from real replies with an invalid key)."""
    return {
        "error": {
            "code": code,
            "message": message,
            "status": status,
            "details": [
                {
                    "@type": "type.googleapis.com/google.rpc.ErrorInfo",
                    "reason": reason,
                    "domain": "googleapis.com",
                    "metadata": {"service": service},
                }
            ],
        }
    }


@pytest.fixture
def calls(monkeypatch):
    """Record requests and answer from a queue of (status, payload)."""
    log = []
    replies = []

    def fake_http(method, url, headers, body, timeout):
        log.append({"method": method, "url": url, "headers": headers, "body": body, "timeout": timeout})
        return replies.pop(0) if replies else (200, {})

    monkeypatch.setattr(ck, "http_json", fake_http)
    return log, replies


def run(env, only=None):
    out = io.StringIO()
    checked, failed = ck.check_keys(env, only, out=out)
    return checked, failed, out.getvalue()


def test_no_keys_makes_no_requests(calls):
    log, _ = calls
    checked, failed, text = run({})
    assert (checked, failed) == (0, 0)
    assert log == []
    assert text.count("no key set") == 4


def test_main_with_no_keys_exits_zero(calls, monkeypatch, tmp_path, capsys):
    for name in ("CRUX_API_KEY", "PSI_API_KEY", "GOOGLE_API_KEY", "YOUTUBE_API_KEY", "KG_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    assert ck.main(["--env-file", str(tmp_path / "missing.env")]) == 0
    assert "Nothing to check yet" in capsys.readouterr().out


def test_crux_ok_and_key_sent_in_header_not_url(calls):
    log, replies = calls
    replies.append((200, {"record": {"key": {"origin": "https://web.dev"}}}))
    checked, failed, text = run({"CRUX_API_KEY": FAKE_KEY}, only={"crux"})
    assert (checked, failed) == (1, 0)
    req = log[0]
    assert req["method"] == "POST"
    assert req["url"] == "https://chromeuxreport.googleapis.com/v1/records:queryRecord"
    assert req["body"] == {"origin": "https://web.dev"}
    assert req["headers"]["X-goog-api-key"] == FAKE_KEY
    assert FAKE_KEY not in req["url"]
    assert FAKE_KEY not in text
    assert "OK Chrome UX Report API [CRUX_API_KEY]: OK" in text


def test_requests_for_each_api(calls):
    log, replies = calls
    replies.extend(
        [
            (200, {"record": {}}),
            (200, {"lighthouseResult": {}}),
            (200, {"items": []}),
            (200, {"itemListElement": []}),
        ]
    )
    checked, failed, _ = run({"GOOGLE_API_KEY": FAKE_KEY})
    assert (checked, failed) == (4, 0)
    urls = [r["url"] for r in log]
    assert "pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Fexample.com&category=performance" in urls[1]
    assert log[1]["timeout"] >= 60
    assert urls[2].startswith("https://www.googleapis.com/youtube/v3/videos?part=id&id=")
    assert urls[3] == "https://kgsearch.googleapis.com/v1/entities:search?query=Google&limit=1"


def test_falls_back_to_google_api_key(calls):
    _, replies = calls
    replies.append((200, {"record": {}}))
    _, _, text = run({"GOOGLE_API_KEY": FAKE_KEY}, only={"crux"})
    assert "[GOOGLE_API_KEY]" in text


def test_own_key_beats_fallback(calls):
    log, replies = calls
    replies.append((200, {"record": {}}))
    run({"CRUX_API_KEY": FAKE_KEY, "GOOGLE_API_KEY": "other" * 8}, only={"crux"})
    assert log[0]["headers"]["X-goog-api-key"] == FAKE_KEY


@pytest.mark.parametrize(
    "status,gstatus,reason,expect",
    [
        (403, "PERMISSION_DENIED", "SERVICE_DISABLED", "isn't switched on"),
        (403, "PERMISSION_DENIED", "API_KEY_SERVICE_BLOCKED", "API restrictions leave this API out"),
        (400, "INVALID_ARGUMENT", "API_KEY_INVALID", "doesn't recognise this key"),
        (403, "PERMISSION_DENIED", "API_KEY_HTTP_REFERRER_BLOCKED", "restricted to websites"),
        (403, "PERMISSION_DENIED", "API_KEY_IP_ADDRESS_BLOCKED", "IP addresses"),
        (429, "RESOURCE_EXHAUSTED", "RATE_LIMIT_EXCEEDED", "Too many requests"),
    ],
)
def test_errors_explained_in_plain_english(calls, status, gstatus, reason, expect):
    _, replies = calls
    replies.append((status, google_error(status, gstatus, reason, "Google's own message.")))
    checked, failed, text = run({"CRUX_API_KEY": FAKE_KEY}, only={"crux"})
    assert (checked, failed) == (1, 1)
    assert expect in text
    assert reason in text
    assert "https://console.cloud.google.com/apis/library/chromeuxreport.googleapis.com" in text


def test_youtube_legacy_quota_reason(calls):
    _, replies = calls
    payload = {"error": {"code": 403, "message": "quota", "errors": [{"reason": "quotaExceeded"}]}}
    replies.append((403, payload))
    _, failed, text = run({"YOUTUBE_API_KEY": FAKE_KEY}, only={"youtube"})
    assert failed == 1
    assert "daily quota" in text


def test_key_never_printed_even_if_google_echoes_it(calls):
    _, replies = calls
    replies.append((400, google_error(400, "INVALID_ARGUMENT", "API_KEY_INVALID", f"bad key {FAKE_KEY}")))
    _, _, text = run({"CRUX_API_KEY": FAKE_KEY}, only={"crux"})
    assert FAKE_KEY not in text
    assert "[key hidden]" in text


def test_crux_404_means_key_works(calls):
    _, replies = calls
    replies.append((404, google_error(404, "NOT_FOUND", "", "chrome ux report data not found")))
    checked, failed, text = run({"CRUX_API_KEY": FAKE_KEY}, only={"crux"})
    assert (checked, failed) == (1, 0)
    assert "the key works" in text


def test_network_error_reported(calls):
    _, replies = calls
    replies.append((0, {"error": {"message": "Couldn't reach Google: timed out"}}))
    _, failed, text = run({"KG_API_KEY": FAKE_KEY}, only={"kg"})
    assert failed == 1
    assert "Couldn't reach Google" in text


def test_200_without_expected_field_is_a_failure(calls):
    _, replies = calls
    replies.append((200, {"something": "else"}))
    _, failed, _ = run({"PSI_API_KEY": FAKE_KEY}, only={"psi"})
    assert failed == 1


def test_main_exit_code_on_failure(calls, monkeypatch, tmp_path, capsys):
    _, replies = calls
    replies.append((400, google_error(400, "INVALID_ARGUMENT", "API_KEY_INVALID", "API key not valid.")))
    env_file = tmp_path / ".env"
    env_file.write_text(f"CRUX_API_KEY={FAKE_KEY}\n")
    monkeypatch.delenv("CRUX_API_KEY", raising=False)
    assert ck.main(["--env-file", str(env_file), "--only", "crux"]) == 1
    out = capsys.readouterr().out
    assert FAKE_KEY not in out
    assert "1 of 1 checks failed" in out


def test_env_file_parsing(tmp_path):
    f = tmp_path / ".env"
    f.write_text(
        "# comment\n"
        "CRUX_API_KEY=abc\n"
        "export PSI_API_KEY='quoted value'\n"
        'KG_API_KEY="dq"\n'
        "YOUTUBE_API_KEY=plain # trailing comment\n"
        "EMPTY=\n"
        "not a line\n"
    )
    env = ck.load_env_file(f)
    assert env["CRUX_API_KEY"] == "abc"
    assert env["PSI_API_KEY"] == "quoted value"
    assert env["KG_API_KEY"] == "dq"
    assert env["YOUTUBE_API_KEY"] == "plain"
    assert env["EMPTY"] == ""
    assert ck.load_env_file(tmp_path / "nope") == {}


def test_environment_wins_over_env_file(tmp_path, monkeypatch):
    f = tmp_path / ".env"
    f.write_text("CRUX_API_KEY=from-file\n")
    monkeypatch.setenv("CRUX_API_KEY", "from-env")
    assert ck.merged_env(f)["CRUX_API_KEY"] == "from-env"


def test_signin_without_gcloud_prints_guidance(monkeypatch, calls):
    log, _ = calls
    monkeypatch.setattr(ck.shutil, "which", lambda name: None)
    out = io.StringIO()
    checked, failed = ck.check_signin({}, None, try_adc=True, out=out)
    text = out.getvalue()
    assert (checked, failed) == (0, 0)
    assert log == []
    assert "gcloud isn't installed" in text
    for name in ("Search Console API", "BigQuery API", "Merchant API", "Business Profile APIs"):
        assert name in text


def test_signin_with_adc_lists_counts_and_hides_token(monkeypatch, calls):
    log, replies = calls
    token = "fake-access-token-for-tests"
    monkeypatch.setattr(ck, "gcloud_token", lambda: token)
    replies.extend(
        [
            (200, {"siteEntry": [{"siteUrl": "sc-domain:example.com"}, {"siteUrl": "https://example.org/"}]}),
            (
                403,
                google_error(
                    403,
                    "PERMISSION_DENIED",
                    "ACCESS_TOKEN_SCOPE_INSUFFICIENT",
                    "Request had insufficient authentication scopes.",
                ),
            ),
        ]
    )
    out = io.StringIO()
    checked, failed = ck.check_signin({"GOOGLE_CLOUD_PROJECT": "my-seo-data"}, {"gsc", "ga4"}, True, out=out)
    text = out.getvalue()
    assert (checked, failed) == (2, 1)
    assert "2 Search Console properties visible" in text
    assert "example.com" not in text  # counts only, no names
    assert "analytics.readonly" in text
    assert token not in text
    assert all(r["method"] == "GET" for r in log)
    assert log[0]["headers"]["x-goog-user-project"] == "my-seo-data"
    assert log[0]["url"] == "https://www.googleapis.com/webmasters/v3/sites"


def test_signin_not_tried_without_flag(monkeypatch, calls):
    log, _ = calls
    monkeypatch.setattr(ck, "gcloud_token", lambda: pytest.fail("must not call gcloud"))
    out = io.StringIO()
    ck.check_signin({}, None, try_adc=False, out=out)
    assert log == []
    assert "--signin" in out.getvalue()


def test_gcloud_token_handles_failure(monkeypatch):
    monkeypatch.setattr(ck.shutil, "which", lambda name: "/usr/bin/gcloud")

    class Result:
        returncode = 1
        stdout = ""

    assert ck.gcloud_token(run=lambda *a, **k: Result()) == ""


def test_http_json_reads_error_body(monkeypatch):
    import urllib.error

    body = io.BytesIO(b'{"error": {"code": 403, "status": "PERMISSION_DENIED"}}')

    def raise_http(req, timeout, context):
        raise urllib.error.HTTPError(req.full_url, 403, "Forbidden", {}, body)

    monkeypatch.setattr(ck.urllib.request, "urlopen", raise_http)
    status, payload = ck.http_json("GET", "https://example.invalid/", {}, None, 5)
    assert status == 403
    assert payload["error"]["status"] == "PERMISSION_DENIED"


def test_http_json_explains_missing_certificates(monkeypatch):
    import ssl
    import urllib.error

    def raise_ssl(req, timeout, context):
        raise urllib.error.URLError(ssl.SSLCertVerificationError("certificate verify failed"))

    monkeypatch.setattr(ck.urllib.request, "urlopen", raise_ssl)
    status, payload = ck.http_json("GET", "https://example.invalid/", {}, None, 5)
    assert status == 0
    assert "Install Certificates.command" in payload["error"]["message"]


def test_ssl_context_verifies_certificates():
    import ssl

    ctx = ck.ssl_context()
    assert ctx.verify_mode == ssl.CERT_REQUIRED
    assert ctx.check_hostname
