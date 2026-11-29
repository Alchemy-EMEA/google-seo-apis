# Cursor

Copy the servers you want from [mcp.json](mcp.json) into `~/.cursor/mcp.json` (every project) or `.cursor/mcp.json`
(one project), replacing the placeholders. Cursor uses the standard `mcpServers` format
([Cursor MCP docs](https://cursor.com/docs/context/mcp)); each server's entry is the one in its own README (see
[../README.md](../README.md) for sources).

Chrome DevTools MCP also has a one-click install for Cursor in its
[client configurations](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md).

Cursor can read values from your environment with `${env:NAME}`, for example
`"GOOGLE_CLOUD_PROJECT": "${env:GOOGLE_CLOUD_PROJECT}"`, so the file holds no project details.

**Remote BigQuery** in Cursor uses static OAuth, from Google's
[Cursor section](https://docs.cloud.google.com/mcp/configure-mcp-ai-application#client-specific-guidance): create a
Google OAuth client (Web application) with the redirect URI `http://localhost:8787/callback` for the desktop app, then
add a server with `"url": "https://bigquery.googleapis.com/mcp"` and an `auth` object holding `CLIENT_ID` and
`CLIENT_SECRET`. Keep the secret out of the file with `"CLIENT_SECRET": "${env:BIGQUERY_MCP_CLIENT_SECRET}"`.
