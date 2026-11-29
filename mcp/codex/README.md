# Codex

Paste the blocks you want from [config.toml](config.toml) into `~/.codex/config.toml`, replacing the placeholders. Each
block cites its source. Check with `codex mcp list`, or `/mcp` in the Codex TUI.
Codex MCP docs: [developers.openai.com/codex/mcp](https://developers.openai.com/codex/mcp).

Or add them from the command line. Chrome DevTools, from
[chrome-devtools-mcp, client configurations, Codex](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md):

```bash
codex mcp add chrome-devtools -- npx chrome-devtools-mcp@latest
```

Google Analytics, using `codex mcp add <name> --env VAR=VALUE -- <command>` from Codex's docs with the command and env
from the [google-analytics-mcp README](https://github.com/googleanalytics/google-analytics-mcp):

```bash
codex mcp add analytics-mcp --env GOOGLE_APPLICATION_CREDENTIALS=PATH_TO_CREDENTIALS_JSON --env GOOGLE_CLOUD_PROJECT=YOUR_PROJECT_ID -- pipx run analytics-mcp
```

On Windows 11, chrome-devtools-mcp's guide has a Codex block with `cmd /c` and a longer startup timeout; use that
instead.
