"""Every MCP config snippet parses, names only official servers, and holds no secrets; the README prompt is right."""

import json
import re
import sys

import pytest
from conftest import ROOT

MCP = ROOT / "mcp"
JSON_FILES = sorted(p for p in MCP.rglob("*.json"))
OFFICIAL_COMMANDS = {
    "chrome-devtools-mcp@latest",
    "analytics-mcp",
    "git+https://github.com/googleads/google-ads-mcp.git",
    "@toolbox-sdk/server",
}
SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z_\-]{35}"),  # Google API key
    re.compile(r"ya29\.[0-9A-Za-z_\-]+"),  # OAuth access token
    re.compile(r"1//[0-9A-Za-z_\-]{20,}"),  # OAuth refresh token
    re.compile(r"GOCSPX-[0-9A-Za-z_\-]+"),  # OAuth client secret
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def servers(data):
    return data.get("mcpServers") or data.get("servers") or {}


def test_found_every_agent_config():
    names = {p.relative_to(MCP).as_posix() for p in JSON_FILES}
    assert {
        "claude-code/.mcp.json",
        "cursor/mcp.json",
        "gemini-cli/settings.json",
        "gemini-cli/bigquery-remote/gemini-extension.json",
        "vscode-copilot/mcp.json",
        "vscode-copilot/bigquery-remote.mcp.json",
        "windsurf/mcp_config.json",
    } <= names
    assert (MCP / "codex" / "config.toml").is_file()


@pytest.mark.parametrize("path", JSON_FILES, ids=lambda p: p.relative_to(MCP).as_posix())
def test_json_parses_and_uses_official_servers(path):
    data = json.loads(path.read_text())
    entries = servers(data)
    assert entries, f"{path} has no servers"
    for name, cfg in entries.items():
        if "command" in cfg:
            assert cfg["command"] in ("npx", "pipx")
            assert OFFICIAL_COMMANDS & set(cfg["args"]), f"{name} in {path} isn't an official server"
        else:
            url = cfg.get("url") or cfg.get("httpUrl")
            assert url == "https://bigquery.googleapis.com/mcp"
        if name == "analytics-mcp":
            assert "--allow-write" not in cfg["args"]
        if name == "google-ads-mcp":
            assert cfg["env"]["GOOGLE_ADS_MCP_TOOLS_CONFIG"].endswith("mcp/google-ads/tools_config.readonly.yaml")
        if name == "bigquery" and "command" in cfg:
            assert cfg["env"]["BIGQUERY_READONLY"] == "true"


@pytest.mark.parametrize("name", ["mcp.json", "bigquery-remote.mcp.json"])
def test_vscode_entries_have_type(name):
    data = json.loads((MCP / "vscode-copilot" / name).read_text())
    assert all(cfg.get("type") in ("stdio", "http") for cfg in data["servers"].values())


def test_vscode_main_file_needs_no_oauth():
    data = json.loads((MCP / "vscode-copilot" / "mcp.json").read_text())
    assert all(cfg["type"] == "stdio" for cfg in data["servers"].values())


@pytest.mark.skipif(sys.version_info < (3, 11), reason="tomllib is Python 3.11+")
def test_codex_toml_parses():
    import tomllib

    data = tomllib.loads((MCP / "codex" / "config.toml").read_text())
    entries = data["mcp_servers"]
    assert set(entries) == {"chrome-devtools", "analytics-mcp", "google-ads-mcp", "bigquery"}
    for cfg in entries.values():
        assert OFFICIAL_COMMANDS & set(cfg["args"])
        assert cfg["startup_timeout_sec"] >= 60
    assert entries["bigquery"]["env"]["BIGQUERY_READONLY"] == "true"


def test_google_ads_tool_list_is_read_only():
    text = (MCP / "google-ads" / "tools_config.readonly.yaml").read_text()
    lines = {
        line.split(":")[0].strip(): line.split(":")[1].strip()
        for line in text.splitlines()
        if ":" in line and not line.lstrip().startswith("#")
    }
    assert lines["labels"] == "false"
    assert lines["assets"] == "false"
    assert lines["search"] == "true"


def test_no_secrets_anywhere_in_repo():
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts or path.name == ".env":
            continue
        if path.relative_to(ROOT).as_posix() == "tests/test_configs.py":
            continue
        try:
            text = path.read_text()
        except UnicodeDecodeError:
            continue
        for pattern in SECRET_PATTERNS:
            assert not pattern.search(text), f"possible secret in {path.relative_to(ROOT)}"


def readme_prompt():
    readme = (ROOT / "README.md").read_text()
    section = readme.split("## Paste this into your agent", 1)[1]
    match = re.search(r"```text\n(.*?)\n```", section, re.S)
    assert match, "no ```text block under 'Paste this into your agent'"
    return match.group(1)


def test_readme_prompt_is_one_paragraph_starting_like_cwv_workflow():
    prompt = readme_prompt()
    assert prompt.startswith("Clone https://github.com/Alchemy-EMEA/google-seo-apis and read its AGENTS.md.")
    assert "\n\n" not in prompt
    assert all(line.strip() for line in prompt.splitlines())
    assert len(prompt.split()) < 120


def test_agents_md_and_claude_md():
    agents = (ROOT / "AGENTS.md").read_text()
    for must in ("save_key.py", "check_keys.py", "Never commit", "console.cloud.google.com"):
        assert must in agents
    assert "AGENTS.md" in (ROOT / "CLAUDE.md").read_text()


def test_env_example_names_match_scripts():
    import check_keys
    import save_key

    example = (ROOT / ".env.example").read_text()
    for check in check_keys.KEY_CHECKS:
        assert f"{check.env}=" in example
        assert check.env in save_key.ALLOWED
    assert "GOOGLE_API_KEY=" in example
    assert all(line.split("=", 1)[1] == "" for line in example.splitlines() if "=" in line and not line.startswith("#"))


def test_markdown_links_to_repo_files_exist():
    for md in [ROOT / "README.md", ROOT / "AGENTS.md", *MCP.rglob("README.md"), ROOT / "docs" / "apis.md"]:
        for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", md.read_text()):
            path = (md.parent / target.split("#")[0]).resolve()
            assert path.exists(), f"{md.relative_to(ROOT)} links to missing {target}"
    readme = (ROOT / "README.md").read_text()
    for target in re.findall(r'href="(?!https?://)([^"]+)"', readme):
        assert (ROOT / target).exists(), f"README links to missing {target}"
