# GitHub Copilot in VS Code

Copy only the servers you want from [mcp.json](mcp.json) into your **user** MCP config: run **MCP: Open User
Configuration** from the Command Palette (VS Code's format uses `servers` and a `type` for each), and replace the
placeholders. Or run **MCP: Add Server...** and pick **Global**. Then open Chat in **Agent** mode. VS Code docs:
[MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).

Avoid putting these in a project's `.vscode/mcp.json`: that file is usually committed, and the entries hold your
credentials path and project ID. If you do use a workspace file, add `.vscode/mcp.json` to that project's `.gitignore`
first. In a workspace file, VS Code can load variables with `"envFile": "${workspaceFolder}/.env"` on a stdio server.

Chrome DevTools MCP has install buttons and a `code --add-mcp` command in its
[client configurations](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md),
or install it as a plugin: **Chat: Install Plugin From Source**, then `ChromeDevTools/chrome-devtools-mcp`.

**Remote BigQuery** is in its own file, [bigquery-remote.mcp.json](bigquery-remote.mcp.json), because it signs in
with OAuth on first use; add it only if you want it. It follows Google's
[VS Code section](https://docs.cloud.google.com/mcp/configure-mcp-ai-application#client-specific-guidance): the first
tool call opens a "Dynamic client registration not supported" dialog; create a Google OAuth client of type
**Desktop app** at [Google Auth Platform > Clients](https://console.cloud.google.com/auth/clients/create) and enter its
client ID and secret when VS Code asks.

Copilot CLI uses `/mcp add`; see the chrome-devtools-mcp guide above for the fields.
