# GitHub Copilot in VS Code

Copy the servers you want from [mcp.json](mcp.json) into `.vscode/mcp.json` in your workspace (VS Code's format uses
`servers` and a `type` for each), replacing the placeholders. Or run **MCP: Add Server...** from the Command Palette.
Then open Chat in **Agent** mode. VS Code docs:
[MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).

VS Code can load variables from a file with `"envFile": "${workspaceFolder}/.env"` on a stdio server, so the config
file holds no project details.

Chrome DevTools MCP has install buttons and a `code --add-mcp` command in its
[client configurations](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md),
or install it as a plugin: **Chat: Install Plugin From Source**, then `ChromeDevTools/chrome-devtools-mcp`.

**Remote BigQuery** (`bigquery-remote` in mcp.json) follows Google's
[VS Code section](https://docs.cloud.google.com/mcp/configure-mcp-ai-application#client-specific-guidance): the first
tool call opens a "Dynamic client registration not supported" dialog; create a Google OAuth client of type
**Desktop app** at [Google Auth Platform > Clients](https://console.cloud.google.com/auth/clients/create) and enter its
client ID and secret when VS Code asks.

Copilot CLI uses `/mcp add`; see the chrome-devtools-mcp guide above for the fields.
