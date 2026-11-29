# Official Google MCP servers for SEO work

MCP (Model Context Protocol) servers give your coding agent tools: open a page in Chrome and trace it, run a GA4
report, query BigQuery. This folder holds ready-made config for four servers that Google publishes itself, for six
coding agents. Every command, package name, URL and sign-in requirement below comes from the server's own README or
Google's docs, checked on 29 November 2026. Sources are linked in each row.

| Server | What it gives your agent | Runs as | Needs | Source |
|---|---|---|---|---|
| **Chrome DevTools MCP** | Control and inspect a live Chrome: performance traces, network requests, console, screenshots, Lighthouse | `npx -y chrome-devtools-mcp@latest` (npm) | Node.js LTS, Chrome. No Google Cloud project, key or sign-in | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp), [client configurations](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/client-configurations.md) |
| **Google Analytics MCP** | GA4 account and property details, core, funnel, conversion and realtime reports | `pipx run analytics-mcp` (PyPI) | pipx; Analytics Admin API and Analytics Data API enabled; Application Default Credentials (ADC) with `analytics.readonly` | [googleanalytics/google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) |
| **Google Ads MCP** | GAQL queries, accessible customers, field metadata (we switch off the tools that change an account) | `pipx run --spec git+https://github.com/googleads/google-ads-mcp.git google-ads-mcp` | Python 3.11+, pipx; Google Ads API enabled; ADC with the `adwords` scope | [googleads/google-ads-mcp](https://github.com/googleads/google-ads-mcp) |
| **BigQuery**, local: MCP Toolbox for Databases | List datasets and tables, run SQL, forecast, contribution analysis | `npx -y @toolbox-sdk/server --prebuilt bigquery --stdio` (npm) | Node.js; BigQuery API; ADC; `BIGQUERY_PROJECT`; role BigQuery User | [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox) ([BigQuery README](https://github.com/googleapis/mcp-toolbox/blob/main/docs/BIGQUERY_README.md), [env vars](https://github.com/googleapis/mcp-toolbox/blob/main/docs/en/integrations/bigquery/prebuilt-configs/bigquery.md)) |
| **BigQuery**, remote: run by Google | The same kind of tools, from Google's endpoint `https://bigquery.googleapis.com/mcp` (Streamable HTTP) | nothing to install | OAuth 2.0 client; roles MCP Tool User, BigQuery Job User, BigQuery Data Viewer; scope `https://www.googleapis.com/auth/bigquery` | [Use the BigQuery MCP server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp), [Configure MCP in an AI application](https://docs.cloud.google.com/mcp/configure-mcp-ai-application) |

Chrome DevTools, Google Analytics, MCP Toolbox and the remote BigQuery server are listed in Google's index of official
MCP servers, [google/mcp](https://github.com/google/mcp). The Google Ads server isn't in that index; it is published
in [googleads](https://github.com/googleads), the GitHub organisation behind Google's official Google Ads API client
libraries.

**Search Console has no official MCP server.** Google's index (checked 29 November 2026) lists none. To give an agent
Search Console data, either call the Search Console API from a script (sign-in set up in [AGENTS.md](../AGENTS.md)),
or switch on Search Console's bulk data export to BigQuery and use the BigQuery server above. We don't configure
third-party Search Console servers; if you choose one, read its code and permissions first.

## Things the servers do that you should know about

- **Chrome DevTools MCP** sends usage statistics to Google by default (opt out with `--no-usage-statistics`), and its
  performance tools may send traced URLs to the CrUX API to fetch field data (switch off with
  `--no-performance-crux`). It can see everything in the browser it controls, so don't sign in to anything private in
  that window. All from its README's "Disclaimers" and "Usage statistics" sections.
- **Google Analytics MCP** is read-only unless you start it with `--allow-write`. Our configs don't.
- **Google Ads MCP** has tools that change accounts (assets and labels), guarded by a propose-and-confirm step. Our
  configs point `GOOGLE_ADS_MCP_TOOLS_CONFIG` at [google-ads/tools_config.readonly.yaml](google-ads/tools_config.readonly.yaml),
  which switches those tools off. Its README notes that API calls carry a telemetry header Google uses for usage
  statistics, and that connecting an agent exposes your accessible Google Ads account data to it. The README doesn't
  ask for a developer token; the server reads `GOOGLE_ADS_DEVELOPER_TOKEN` if you set one
  (`ads_mcp/utils.py`). Add `GOOGLE_ADS_LOGIN_CUSTOMER_ID` if you reach accounts through a manager account.
- **BigQuery (Toolbox)**: our configs set `BIGQUERY_READONLY=true` (no writes) and
  `BIGQUERY_MAXIMUM_BYTES_BILLED=10737418240`, so any query that would scan more than 10 GiB fails before it runs and
  costs nothing. BigQuery's free tier is 1 TiB of queries a month; remove or raise the cap if you need to.
- **BigQuery (remote)**: `execute_sql_readonly` allows only reads; `execute_sql` can write. Results are capped at
  3,000 rows and queries at three minutes (Google's "Limitations" section).

## Config for each agent

The placeholders are the ones the official READMEs use: replace `PATH_TO_CREDENTIALS_JSON` (the path
`gcloud auth application-default login` prints), `YOUR_PROJECT_ID` (your Google Cloud project ID) and
`ABSOLUTE_PATH_TO_THIS_REPO`. Add only the servers you need.

| Agent | Folder | Goes in |
|---|---|---|
| Claude Code | [claude-code/](claude-code/) | `claude mcp add ... --scope user`, or `.mcp.json` in a project |
| Codex | [codex/](codex/) | `~/.codex/config.toml` |
| Cursor | [cursor/](cursor/) | `~/.cursor/mcp.json`, or `.cursor/mcp.json` in a project |
| Gemini CLI | [gemini-cli/](gemini-cli/) | `~/.gemini/settings.json`; remote BigQuery as an extension |
| GitHub Copilot in VS Code | [vscode-copilot/](vscode-copilot/) | `.vscode/mcp.json`, or your user MCP config |
| Windsurf (now Devin Desktop) | [windsurf/](windsurf/) | `~/.config/devin/mcp_config.json` |

The JSON and TOML files are checked by the tests (`tests/test_configs.py`), so they always parse.
