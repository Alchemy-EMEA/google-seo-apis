# Gemini CLI

Copy the servers you want from [settings.json](settings.json) into the `mcpServers` object of `~/.gemini/settings.json`,
replacing the placeholders. Check with `/mcp` in Gemini CLI.
Gemini CLI MCP docs: [docs/tools/mcp-server.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md).

Gemini CLI hides environment variables whose names contain KEY, TOKEN, SECRET or CREDENTIAL from MCP servers unless
you list them in the server's `env`, which is why `GOOGLE_APPLICATION_CREDENTIALS` is spelled out in each entry.

From the command line, Chrome DevTools
([client configurations, Gemini CLI](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md)):

```bash
gemini mcp add -s user chrome-devtools npx chrome-devtools-mcp@latest
# or as an extension with its skills:
gemini extensions install --auto-update https://github.com/ChromeDevTools/chrome-devtools-mcp
```

**Remote BigQuery** follows Google's [Gemini CLI section](https://docs.cloud.google.com/mcp/configure-mcp-ai-application#client-specific-guidance):

1. `gcloud auth application-default login --scopes=https://www.googleapis.com/auth/bigquery,https://www.googleapis.com/auth/cloud-platform`
2. Copy [bigquery-remote/gemini-extension.json](bigquery-remote/gemini-extension.json) to
   `~/.gemini/extensions/bigquery-remote/gemini-extension.json` and replace `YOUR_PROJECT_ID`.
3. Start `gemini` and run `/mcp`.

**Check your plan first.** Google's page says Gemini CLI was due to be replaced by Antigravity CLI for unpaid-tier
and Google One users on 18 June 2026. That date has passed, so if you're on one of those plans, check
[Google's transition notice](https://docs.cloud.google.com/mcp/configure-mcp-ai-application#client-specific-guidance)
before using this config.
