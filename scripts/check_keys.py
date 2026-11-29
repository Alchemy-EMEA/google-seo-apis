#!/usr/bin/env python3
"""Check that your Google API keys work, with one small real request per key.

Reads keys from the environment and from a .env file in the repo root (the environment wins). For each key that is
set it makes one request and prints OK, or what went wrong in plain English. It never prints a key.

    python3 scripts/check_keys.py              # check every key that is set
    python3 scripts/check_keys.py --only crux  # just one API
    python3 scripts/check_keys.py --signin     # also try the sign-in APIs with gcloud's Application Default Credentials

Python 3.10+, standard library only. Network calls go only to Google's APIs.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import ssl
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT = 30
PSI_TIMEOUT = 120  # a Lighthouse run takes a while


@dataclass
class KeyCheck:
    id: str
    name: str
    env: str
    service: str  # the service name to enable, e.g. chromeuxreport.googleapis.com
    method: str
    url: str
    body: dict | None = None
    expect: str = ""  # a top-level field a working reply contains
    timeout: int = TIMEOUT
    params: dict = field(default_factory=dict)


KEY_CHECKS = [
    KeyCheck(
        id="crux",
        name="Chrome UX Report API",
        env="CRUX_API_KEY",
        service="chromeuxreport.googleapis.com",
        method="POST",
        url="https://chromeuxreport.googleapis.com/v1/records:queryRecord",
        body={"origin": "https://web.dev"},
        expect="record",
    ),
    KeyCheck(
        id="psi",
        name="PageSpeed Insights API",
        env="PSI_API_KEY",
        service="pagespeedonline.googleapis.com",
        method="GET",
        url="https://www.googleapis.com/pagespeedonline/v5/runPagespeed",
        params={"url": "https://example.com", "category": "performance", "strategy": "mobile"},
        expect="lighthouseResult",
        timeout=PSI_TIMEOUT,
    ),
    KeyCheck(
        id="youtube",
        name="YouTube Data API v3",
        env="YOUTUBE_API_KEY",
        service="youtube.googleapis.com",
        method="GET",
        url="https://www.googleapis.com/youtube/v3/videos",
        # A public video used in Google's own YouTube API examples. Any public video id works.
        params={"part": "id", "id": "Ks-_Mh1QhMc"},
        expect="items",
    ),
    KeyCheck(
        id="kg",
        name="Knowledge Graph Search API",
        env="KG_API_KEY",
        service="kgsearch.googleapis.com",
        method="GET",
        url="https://kgsearch.googleapis.com/v1/entities:search",
        params={"query": "Google", "limit": "1"},
        expect="itemListElement",
    ),
]

FALLBACK_ENV = "GOOGLE_API_KEY"


@dataclass
class SigninCheck:
    id: str
    name: str
    scope: str
    url: str
    count_field: str
    noun: str
    note: str


SIGNIN_CHECKS = [
    SigninCheck(
        id="gsc",
        name="Search Console API",
        scope="https://www.googleapis.com/auth/webmasters.readonly",
        url="https://www.googleapis.com/webmasters/v3/sites",
        count_field="siteEntry",
        noun="Search Console properties",
        note="Sign-in only (OAuth 2.0); no API key. Free within usage limits.",
    ),
    SigninCheck(
        id="ga4",
        name="Google Analytics Admin and Data APIs",
        scope="https://www.googleapis.com/auth/analytics.readonly",
        url="https://analyticsadmin.googleapis.com/v1beta/accountSummaries",
        count_field="accountSummaries",
        noun="Google Analytics accounts",
        note="Sign-in or service account. The check lists accounts with the Admin API; reports use the Data API.",
    ),
    SigninCheck(
        id="bigquery",
        name="BigQuery API",
        scope="https://www.googleapis.com/auth/bigquery.readonly",
        url="https://bigquery.googleapis.com/bigquery/v2/projects",
        count_field="projects",
        noun="Google Cloud projects BigQuery can see",
        note="Sign-in or service account. Free tier: 1 TiB of queries and 10 GiB of storage a month.",
    ),
    SigninCheck(
        id="merchant",
        name="Merchant API",
        scope="https://www.googleapis.com/auth/content",
        url="https://merchantapi.googleapis.com/accounts/v1/accounts",
        count_field="accounts",
        noun="Merchant Center accounts",
        note="Sign-in or service account; API keys are not supported. Register your Cloud project once (registerGcp).",
    ),
    SigninCheck(
        id="gbp",
        name="Business Profile APIs",
        scope="https://www.googleapis.com/auth/business.manage",
        url="https://mybusinessaccountmanagement.googleapis.com/v1/accounts",
        count_field="accounts",
        noun="Business Profile accounts",
        note="Needs Google's approval first: until then the quota is 0 requests a minute.",
    ),
]

# What each error reason from Google means, in plain words. Reasons come from the ErrorInfo detail Google returns
# (https://cloud.google.com/apis/design/errors) and, for older APIs such as YouTube, the "errors" list.
REASONS = {
    "API_KEY_INVALID": "Google doesn't recognise this key. Check you copied all of it, or create a new one.",
    "API_KEY_EXPIRED": "This key has expired. Create a new one.",
    "SERVICE_DISABLED": "The API isn't switched on in this key's project. Enable it (link below), wait a minute, "
    "and run this again.",
    "accessNotConfigured": "The API isn't switched on in this key's project. Enable it (link below), wait a minute, "
    "and run this again.",
    "API_KEY_SERVICE_BLOCKED": "The key's API restrictions leave this API out. Add it under the key's API "
    "restrictions, or use a key meant for it.",
    "API_KEY_HTTP_REFERRER_BLOCKED": "The key is restricted to websites. Scripts send no website, so use an IP "
    "address restriction or none, plus an API restriction.",
    "API_KEY_IP_ADDRESS_BLOCKED": "The key is restricted to IP addresses and this machine's address isn't on the list.",
    "API_KEY_ANDROID_APP_BLOCKED": "The key is restricted to Android apps, so it won't work from a script.",
    "API_KEY_IOS_APP_BLOCKED": "The key is restricted to iOS apps, so it won't work from a script.",
    "RATE_LIMIT_EXCEEDED": "Too many requests in a short time. Wait a minute and try again.",
    "rateLimitExceeded": "Too many requests in a short time. Wait a minute and try again.",
    "RESOURCE_EXHAUSTED": "The project has used up this quota for now. Check the API's Quotas page.",
    "quotaExceeded": "The project has used its daily quota for this API. It resets at midnight Pacific Time.",
    "dailyLimitExceeded": "The project has used its daily quota for this API. It resets at midnight Pacific Time.",
    "BILLING_DISABLED": "This API needs billing switched on for the project.",
    "ACCESS_TOKEN_SCOPE_INSUFFICIENT": "Your sign-in doesn't include this API's scope. Sign in again with it "
    "(see AGENTS.md, Sign-in APIs).",
    "insufficientPermissions": "Your sign-in doesn't include this API's scope. Sign in again with it.",
    "ACCESS_DENIED": "Google refused the request. The key may be missing, or the account has no access.",
}

STATUS_FALLBACK = {
    400: "Google rejected the request as malformed.",
    401: "Google didn't accept the credentials.",
    403: "Google refused the request (permissions or restrictions).",
    404: "Google found nothing at this address.",
    429: "Too many requests or the quota is used up. Wait and try again.",
    500: "Google had a server error. Try again in a minute.",
    503: "The API is temporarily unavailable. Try again in a minute.",
}


def load_env_file(path: Path) -> dict[str, str]:
    """Parse a simple .env file: KEY=VALUE lines, # comments, optional `export ` and quotes."""
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        name, _, value = line.partition("=")
        name, value = name.strip(), value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        elif " #" in value:
            value = value.split(" #", 1)[0].rstrip()
        if name:
            values[name] = value
    return values


def merged_env(env_file: Path | None) -> dict[str, str]:
    env = load_env_file(env_file) if env_file else {}
    env.update({k: v for k, v in os.environ.items() if v})
    return env


def http_json(method: str, url: str, headers: dict, body: dict | None, timeout: int) -> tuple[int, dict]:
    """Make one request and return (HTTP status, parsed JSON). Network errors come back as status 0."""
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl_context()) as resp:
            return resp.status, _parse(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, _parse(e.read())
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        reason = getattr(e, "reason", e)
        if isinstance(reason, ssl.SSLCertVerificationError):
            return 0, {"error": {"message": CERT_HELP}}
        return 0, {"error": {"message": f"Couldn't reach Google: {reason}"}}


CERT_HELP = (
    "Python can't check Google's security certificate because it has no list of trusted certificates. "
    "On a Mac with Python from python.org, run 'Install Certificates.command' in the Applications > Python 3.x "
    "folder, or `pip install certifi`, then try again."
)
MAC_SYSTEM_CERTS = Path("/etc/ssl/cert.pem")


def ssl_context() -> ssl.SSLContext:
    """Default certificate checks, with certifi or the macOS system bundle when Python has no certificates of its own
    (python.org builds on macOS ship without them)."""
    try:
        import certifi  # optional: used if installed

        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        pass
    ctx = ssl.create_default_context()
    if not ctx.get_ca_certs() and not ctx.cert_store_stats().get("x509_ca") and MAC_SYSTEM_CERTS.is_file():
        ctx.load_verify_locations(cafile=str(MAC_SYSTEM_CERTS))
    return ctx


def _parse(raw: bytes) -> dict:
    try:
        parsed = json.loads(raw or b"{}")
    except ValueError:
        return {}
    return parsed if isinstance(parsed, dict) else {}


def error_reason(payload: dict) -> str:
    """The most specific reason code in a Google error reply, or ''."""
    err = payload.get("error") if isinstance(payload.get("error"), dict) else {}
    for detail in err.get("details") or []:
        if isinstance(detail, dict) and detail.get("reason"):
            return str(detail["reason"])
    for item in err.get("errors") or []:
        if isinstance(item, dict) and item.get("reason") and item["reason"] not in ("badRequest", "forbidden"):
            return str(item["reason"])
    return str(err.get("status") or "")


def explain(status: int, payload: dict, secrets: list[str]) -> str:
    """A plain-English explanation of a failed reply, with any secret scrubbed out."""
    reason = error_reason(payload)
    message = (payload.get("error") or {}).get("message", "") if isinstance(payload.get("error"), dict) else ""
    text = REASONS.get(reason) or STATUS_FALLBACK.get(status) or "Unexpected reply from Google."
    if status == 0:
        text = message or "Couldn't reach Google. Check your internet connection."
    detail = f" (HTTP {status}{', ' + reason if reason else ''})" if status else ""
    out = f"{text}{detail}"
    if message and status and message not in out:
        out += f"\n      Google said: {message}"
    return redact(out, secrets)


def redact(text: str, secrets: list[str]) -> str:
    for s in secrets:
        if s and len(s) >= 6:
            text = text.replace(s, "[key hidden]")
    return text


def resolve_key(check: KeyCheck, env: dict[str, str]) -> tuple[str, str]:
    """Return (key, env var it came from). Falls back to GOOGLE_API_KEY, like cwv-workflow."""
    if env.get(check.env):
        return env[check.env], check.env
    if env.get(FALLBACK_ENV):
        return env[FALLBACK_ENV], FALLBACK_ENV
    return "", ""


def run_key_check(check: KeyCheck, key: str) -> tuple[bool, str, str]:
    """Make the check's request. Returns (ok, message, reason code)."""
    url = check.url
    if check.params:
        url += "?" + urllib.parse.urlencode(check.params)
    headers = {"X-goog-api-key": key, "Accept": "application/json"}  # key in a header, never in the URL
    if check.body is not None:
        headers["Content-Type"] = "application/json"
    status, payload = http_json(check.method, url, headers, check.body, check.timeout)
    if status == 200 and (not check.expect or check.expect in payload):
        return True, "OK", ""
    if check.id == "crux" and status == 404:
        return True, "OK (the key works; Google has no field data for the test site today)", ""
    if status == 200:
        return False, "Google replied, but not with the data expected. Try again in a minute.", ""
    return False, explain(status, payload, [key]), error_reason(payload)


def enable_link(service: str) -> str:
    return f"https://console.cloud.google.com/apis/library/{service}"


def check_keys(env: dict[str, str], only: set[str] | None, out=sys.stdout) -> tuple[int, int]:
    """Run every key check that has a key. Returns (checked, failed)."""
    checked = failed = 0
    print("API keys", file=out)
    for check in KEY_CHECKS:
        if only and check.id not in only:
            continue
        key, source = resolve_key(check, env)
        if not key:
            print(f"  -  {check.name}: no key set ({check.env} or {FALLBACK_ENV}). Skipped.", file=out)
            continue
        checked += 1
        ok, message, reason = run_key_check(check, key)
        print(f"  {'OK' if ok else 'X '} {check.name} [{source}]: {message}", file=out)
        if not ok:
            failed += 1
            label = "Enable it" if reason in ("SERVICE_DISABLED", "accessNotConfigured") else "API page"
            print(f"      {label}: {enable_link(check.service)} (pick the key's project)", file=out)
    return checked, failed


def gcloud_token(run=subprocess.run) -> str:
    """An access token from gcloud's Application Default Credentials, or '' if there isn't one."""
    if not shutil.which("gcloud"):
        return ""
    try:
        result = run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def check_signin(env: dict[str, str], only: set[str] | None, try_adc: bool, out=sys.stdout) -> tuple[int, int]:
    """Explain the sign-in APIs; with try_adc, make one read-only call to each. Returns (checked, failed)."""
    checks = [c for c in SIGNIN_CHECKS if not only or c.id in only]
    if not checks:
        return 0, 0
    print("\nSign-in APIs (no API key; you sign in with a Google account or a service account)", file=out)
    token = gcloud_token() if try_adc else ""
    if try_adc and not token:
        if not shutil.which("gcloud"):
            print("  gcloud isn't installed, so the optional sign-in check can't run. That's fine:", file=out)
        else:
            print("  gcloud has no Application Default Credentials yet (see AGENTS.md, Sign-in APIs).", file=out)
    checked = failed = 0
    for check in checks:
        if not token:
            print(f"  -  {check.name}: {check.note}", file=out)
            continue
        checked += 1
        headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
        if env.get("GOOGLE_CLOUD_PROJECT"):
            headers["x-goog-user-project"] = env["GOOGLE_CLOUD_PROJECT"]
        status, payload = http_json("GET", check.url, headers, None, TIMEOUT)
        if status == 200:
            n = len(payload.get(check.count_field) or [])
            print(f"  OK {check.name}: signed in; {n} {check.noun} visible.", file=out)
        else:
            failed += 1
            print(f"  X  {check.name}: {explain(status, payload, [token])}", file=out)
            reason = error_reason(payload)
            if reason in ("ACCESS_TOKEN_SCOPE_INSUFFICIENT", "insufficientPermissions"):
                print(f"      Scope needed: {check.scope}", file=out)
            elif reason in ("SERVICE_DISABLED", "accessNotConfigured"):
                print(
                    "      Enable the API in your project, and set the project gcloud bills requests to:\n"
                    "      gcloud auth application-default set-quota-project YOUR_PROJECT_ID"
                    " (or set GOOGLE_CLOUD_PROJECT in .env)",
                    file=out,
                )
    if not try_adc:
        print("  Run with --signin to try them with gcloud's Application Default Credentials (optional).", file=out)
    return checked, failed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check Google API keys with one small request each.")
    parser.add_argument("--env-file", default=str(ROOT / ".env"), help="path to a .env file (default: repo .env)")
    parser.add_argument("--only", help="comma-separated: crux,psi,youtube,kg,gsc,ga4,bigquery,merchant,gbp")
    parser.add_argument("--signin", action="store_true", help="also try the sign-in APIs with gcloud ADC")
    args = parser.parse_args(argv)

    only = {s.strip() for s in args.only.split(",")} if args.only else None
    env = merged_env(Path(args.env_file))
    checked, failed = check_keys(env, only)
    s_checked, s_failed = check_signin(env, only, args.signin)
    checked += s_checked
    failed += s_failed

    print("", flush=True)
    if not checked:
        print("Nothing to check yet. Save a key with: python3 scripts/save_key.py CRUX_API_KEY")
        return 0
    if failed:
        print(f"{failed} of {checked} checks failed. Keys are never printed; fix the step named above and re-run.")
        return 1
    print(f"All {checked} checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
