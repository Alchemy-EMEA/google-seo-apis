# Claude Code

Add each server with `claude mcp add`, at user scope so it works in every project and stays out of any repo. Run
only the lines for the servers you want, after replacing the placeholders. Then run `/mcp` in Claude Code to check
they connect. [.mcp.json](.mcp.json) here is the same set as a project file, if you prefer one.

Claude Code docs for these commands: [code.claude.com/docs/en/mcp](https://code.claude.com/docs/en/mcp).

## Chrome DevTools MCP

From [chrome-devtools-mcp, client configurations, Claude Code](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md):

```bash
claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest
```

Or install it as a plugin, which adds its skills too (same source):

```text
/plugin marketplace add ChromeDevTools/chrome-devtools-mcp
/plugin install chrome-devtools-mcp@chrome-devtools-plugins
```

## Google Analytics MCP

From [google-analytics-mcp, "Configure Claude Code"](https://github.com/googleanalytics/google-analytics-mcp#configure-claude-code):

```bash
claude mcp add analytics-mcp \
  --scope user \
  -e "GOOGLE_APPLICATION_CREDENTIALS=PATH_TO_CREDENTIALS_JSON" \
  -e "GOOGLE_CLOUD_PROJECT=YOUR_PROJECT_ID" \
  -- pipx run analytics-mcp
```

## Google Ads MCP (read-only)

The [google-ads-mcp README](https://github.com/googleads/google-ads-mcp#spawning-locally-via-stdio--adc-mode-a) gives
an `mcpServers` JSON block for any client; this adds that block with `claude mcp add-json`, plus our read-only tool
list:

```bash
claude mcp add-json google-ads-mcp --scope user '{"command":"pipx","args":["run","--spec","git+https://github.com/googleads/google-ads-mcp.git","google-ads-mcp"],"env":{"GOOGLE_APPLICATION_CREDENTIALS":"PATH_TO_CREDENTIALS_JSON","GOOGLE_CLOUD_PROJECT":"YOUR_PROJECT_ID","GOOGLE_ADS_MCP_TOOLS_CONFIG":"ABSOLUTE_PATH_TO_THIS_REPO/mcp/google-ads/tools_config.readonly.yaml"}}'
```

## BigQuery, local (MCP Toolbox for Databases)

Command from [mcp-toolbox, BigQuery README](https://github.com/googleapis/mcp-toolbox/blob/main/docs/BIGQUERY_README.md);
the read-only switch and the 10 GiB scan cap are [documented env vars](https://github.com/googleapis/mcp-toolbox/blob/main/docs/en/integrations/bigquery/prebuilt-configs/bigquery.md):

```bash
claude mcp add bigquery --scope user \
  -e BIGQUERY_PROJECT=YOUR_PROJECT_ID \
  -e BIGQUERY_READONLY=true \
  -e BIGQUERY_MAXIMUM_BYTES_BILLED=10737418240 \
  -- npx -y @toolbox-sdk/server --prebuilt bigquery --stdio
```

## BigQuery, remote (run by Google)

Google's guide for Claude Code ([Configure MCP in an AI application, Claude Code](https://docs.cloud.google.com/mcp/configure-mcp-ai-application#client-specific-guidance))
adds the server as a claude.ai custom connector, which Claude Code then picks up when you're signed in with a
claude.ai account:

1. In the Google Cloud console, open [Google Auth Platform > Clients > Create client](https://console.cloud.google.com/auth/clients/create).
   Application type **Web application**. Under **Authorized redirect URIs**, add `https://claude.ai/api/mcp/auth_callback`.
   Click **Create** and keep the client secret somewhere safe (you see it once).
2. Add a custom connector at [claude.ai/customize/connectors](https://claude.ai/customize/connectors) with the URL
   `https://bigquery.googleapis.com/mcp`, and put the client ID and secret under **Advanced settings**.
3. Run `/mcp` in Claude Code: the connector shows up as coming from claude.ai.

You also need the roles MCP Tool User (`roles/mcp.toolUser`), BigQuery Job User and BigQuery Data Viewer on the project.

To keep it in Claude Code only, Claude Code's own pre-registered OAuth flow should also work (we haven't tested it with
Google): register `http://localhost:8080/callback` as the redirect URI instead, then

```bash
claude mcp add --transport http --scope user \
  --client-id YOUR_CLIENT_ID --client-secret --callback-port 8080 \
  bigquery-remote https://bigquery.googleapis.com/mcp
```

`--client-secret` asks for the secret at a hidden prompt and stores it in your system keychain, not in a config file.

## If a server times out on first start

`npx` and `pipx` download the server the first time. Start Claude Code with a longer timeout once:
`MCP_TIMEOUT=120000 claude`.
