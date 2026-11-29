# Windsurf (now Devin Desktop)

Windsurf's MCP docs now redirect to Devin Desktop's ([docs.devin.ai, MCP configuration](https://docs.devin.ai/cli/extensibility/mcp/configuration)).
Copy the servers you want from [mcp_config.json](mcp_config.json) into `~/.config/devin/mcp_config.json` (all
projects) or `.devin/mcp_config.local.json` (one project, git-ignored), replacing the placeholders. You can also open
**Customize > MCPs** in the Agents window and edit the config file from there.

The format is the standard `mcpServers` block, which chrome-devtools-mcp's
[client configurations](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md)
point Windsurf users to. If your Windsurf still has its own MCP config file, the same block goes there.

Devin's docs document `${env:NAME}` and `${file:/path}` for OAuth fields such as `oauthClientSecret`. For personal
values in `env`, they recommend `.devin/mcp_config.local.json`, which is git-ignored.
