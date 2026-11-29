# google-seo-apis

<p align="center">
  <a href="mcp/claude-code/"><img height="44" alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=claude&logoColor=white"></a>
</p>
<p align="center">
  <a href="mcp/codex/"><img alt="Codex" src="https://img.shields.io/badge/Codex-000000?style=for-the-badge&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjI5IDI5IDEyMiAxMjIiPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik03NS45MSA3My42MjhWNjIuMjMyYzAtLjk2LjM2LTEuNjggMS4xOTktMi4xNmwyMi45MTItMTMuMTk0YzMuMTE5LTEuOCA2LjgzOC0yLjYzOSAxMC42NzYtMi42MzkgMTQuMzk0IDAgMjMuNTExIDExLjE1NyAyMy41MTEgMjMuMDMyIDAgLjgzOSAwIDEuNzk5LS4xMiAyLjc1OGwtMjMuNzUyLTEzLjkxNGMtMS40MzktLjg0LTIuODc5LS44NC00LjMxOCAwTDc1LjkxIDczLjYyN1ptNTMuNDk5IDQ0LjM4M3YtMjcuMjNjMC0xLjY4LS43Mi0yLjg4LTIuMTU5LTMuNzE5TDk3LjE0MiA2OS41NWw5LjgzNi01LjYzOGMuODM5LS40OCAxLjU1OS0uNDggMi4zOTkgMGwyMi45MTIgMTMuMTk1YzYuNTk4IDMuODM5IDExLjAzNSAxMS45OTUgMTEuMDM1IDE5LjkxMiAwIDkuMTE2LTUuMzk3IDE3LjUxMy0xMy45MTUgMjAuOTkydi4wMDFabS02MC41NzctMjMuOTktOS44MzYtNS43NThjLS44NC0uNDgtMS4yLTEuMi0xLjItMi4xNnYtMjYuMzljMC0xMi44MzQgOS44MzctMjIuNTUgMjMuMTUyLTIyLjU1IDUuMDM5IDAgOS43MTYgMS42NzkgMTMuNjc2IDQuNjc4TDcwLjk5MyA1NS41MTZjLTEuNDQuODQtMi4xNiAyLjAzOS0yLjE2IDMuNzE5djM0Ljc4Ny0uMDAyWm0yMS4xNzMgMTIuMjM0TDc1LjkxIDk4LjMzOVY4MS41NDZsMTQuMDk1LTcuOTE3IDE0LjA5NCA3LjkxN3YxNi43OTNsLTE0LjA5NCA3LjkxNlptOS4wNTYgMzYuNDY3Yy01LjAzOCAwLTkuNzE2LTEuNjgtMTMuNjc1LTQuNjc4bDIzLjYzMS0xMy42NzZjMS40MzktLjgzOSAyLjE1OS0yLjAzOCAyLjE1OS0zLjcxOFY4NS44NjNsOS45NTYgNS43NTdjLjg0LjQ4IDEuMiAxLjIgMS4yIDIuMTZ2MjYuMzg5YzAgMTIuODM1LTkuOTU3IDIyLjU1Mi0yMy4yNyAyMi41NTJ2LjAwMVptLTI4LjQzLTI2Ljc1TDQ3LjcyIDEwMi43NzhjLTYuNTk5LTMuODQtMTEuMDM2LTExLjk5Ni0xMS4wMzYtMTkuOTEzIDAtOS4yMzYgNS41MTgtMTcuNTEzIDE0LjAzNC0yMC45OTJ2MjcuMzVjMCAxLjY4LjcyIDIuODc5IDIuMTYgMy43MThsMjkuOTg5IDE3LjM5My05LjgzNyA1LjYzOGMtLjg0LjQ4LTEuNTYuNDgtMi4zOTkgMFptLTEuMzE4IDE5LjY3M2MtMTMuNTU1IDAtMjMuNTEyLTEwLjE5Ni0yMy41MTItMjIuNzkyIDAtLjk1OS4xMi0xLjkxOS4yNC0yLjg3OWwyMy42MyAxMy42NzVjMS40NC44NCAyLjg4Ljg0IDQuMzIgMGwzMC4xMDgtMTcuMzkydjExLjM5NWMwIC45Ni0uMzYxIDEuNjgtMS4yIDIuMTZsLTIyLjkxMiAxMy4xOTRjLTMuMTE5IDEuOC02LjgzNyAyLjYzOS0xMC42NzUgMi42MzlabTI5Ljc0OCAxNC4yNzRjMTQuNTE1IDAgMjYuNjMtMTAuMzE2IDI5LjM5LTIzLjk5MSAxMy40MzQtMy40NzkgMjIuMDcxLTE2LjA3NCAyMi4wNzEtMjguOTEgMC04LjM5Ni0zLjU5OC0xNi41NTMtMTAuMDc2LTIyLjQzLjYtMi41Mi45Ni01LjAzOS45Ni03LjU1NyAwLTE3LjE1My0xMy45MTUtMjkuOTktMjkuOTg5LTI5Ljk5LTMuMjM5IDAtNi4zNTguNDgtOS40NzcgMS41Ni01LjM5OC01LjI3OC0xMi44MzUtOC42MzctMjAuOTkyLTguNjM3LTE0LjUxNSAwLTI2LjYzIDEwLjMxNi0yOS4zOSAyMy45OTEtMTMuNDM0IDMuNDgtMjIuMDcgMTYuMDc0LTIyLjA3IDI4LjkxIDAgOC4zOTYgMy41OTggMTYuNTUzIDEwLjA3NSAyMi40MzEtLjYgMi41MTktLjk2IDUuMDM4LS45NiA3LjU1NiAwIDE3LjE1NCAxMy45MTUgMjkuOTg5IDI5Ljk5IDI5Ljk4OSAzLjIzOCAwIDYuMzU3LS40NzkgOS40NzYtMS41NTkgNS4zOTcgNS4yNzggMTIuODM1IDguNjM3IDIwLjk5MiA4LjYzN1oiLz48L3N2Zz4="></a>
  <a href="mcp/cursor/"><img alt="Cursor" src="https://img.shields.io/badge/Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white"></a>
  <a href="mcp/gemini-cli/"><img alt="Gemini CLI" src="https://img.shields.io/badge/Gemini_CLI-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white"></a>
  <a href="mcp/vscode-copilot/"><img alt="GitHub Copilot" src="https://img.shields.io/badge/GitHub_Copilot-000000?style=for-the-badge&logo=githubcopilot&logoColor=white"></a>
  <a href="mcp/windsurf/"><img alt="Windsurf" src="https://img.shields.io/badge/Windsurf-0B100F?style=for-the-badge&logo=windsurf&logoColor=white"></a>
</p>

Paste one prompt into your coding agent and it walks you through setting up the free Google APIs and the official
Google MCP servers used in SEO work: Core Web Vitals field data, PageSpeed Insights, Search Console, GA4, BigQuery and
more. You choose what you need from a menu. You click **Create** and **Enable** in Google's console yourself (or, if you
use gcloud, approve each command before the agent runs it), and you type your keys into a hidden prompt on your own
machine, so they never go into the chat.

Built for Claude Code first. Codex, Cursor, Gemini CLI, GitHub Copilot and Windsurf work too.

## Paste this into your agent

```text
Clone https://github.com/Alchemy-EMEA/google-seo-apis and read its AGENTS.md. Then walk me through setting up the
free Google APIs and official Google MCP servers I need for SEO work: show me the menu and ask what I want, give me
the exact Google Cloud console links so I click Create and Enable myself, have me type any keys into the hidden
prompt in my own terminal rather than this chat, run the key check, and add the MCP servers I pick to your config.
```

| Agent | Where to paste it |
|---|---|
| <img src="https://img.shields.io/badge/-D97757?style=flat-square&logo=claude&logoColor=white" alt=""> **Claude Code** | Run `claude` in a terminal and paste. Later, start `claude` inside the cloned `google-seo-apis` folder and `/google-seo-apis` starts the same walk-through (the skill only loads there). |
| <img src="https://img.shields.io/badge/-000000?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjI5IDI5IDEyMiAxMjIiPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik03NS45MSA3My42MjhWNjIuMjMyYzAtLjk2LjM2LTEuNjggMS4xOTktMi4xNmwyMi45MTItMTMuMTk0YzMuMTE5LTEuOCA2LjgzOC0yLjYzOSAxMC42NzYtMi42MzkgMTQuMzk0IDAgMjMuNTExIDExLjE1NyAyMy41MTEgMjMuMDMyIDAgLjgzOSAwIDEuNzk5LS4xMiAyLjc1OGwtMjMuNzUyLTEzLjkxNGMtMS40MzktLjg0LTIuODc5LS44NC00LjMxOCAwTDc1LjkxIDczLjYyN1ptNTMuNDk5IDQ0LjM4M3YtMjcuMjNjMC0xLjY4LS43Mi0yLjg4LTIuMTU5LTMuNzE5TDk3LjE0MiA2OS41NWw5LjgzNi01LjYzOGMuODM5LS40OCAxLjU1OS0uNDggMi4zOTkgMGwyMi45MTIgMTMuMTk1YzYuNTk4IDMuODM5IDExLjAzNSAxMS45OTUgMTEuMDM1IDE5LjkxMiAwIDkuMTE2LTUuMzk3IDE3LjUxMy0xMy45MTUgMjAuOTkydi4wMDFabS02MC41NzctMjMuOTktOS44MzYtNS43NThjLS44NC0uNDgtMS4yLTEuMi0xLjItMi4xNnYtMjYuMzljMC0xMi44MzQgOS44MzctMjIuNTUgMjMuMTUyLTIyLjU1IDUuMDM5IDAgOS43MTYgMS42NzkgMTMuNjc2IDQuNjc4TDcwLjk5MyA1NS41MTZjLTEuNDQuODQtMi4xNiAyLjAzOS0yLjE2IDMuNzE5djM0Ljc4Ny0uMDAyWm0yMS4xNzMgMTIuMjM0TDc1LjkxIDk4LjMzOVY4MS41NDZsMTQuMDk1LTcuOTE3IDE0LjA5NCA3LjkxN3YxNi43OTNsLTE0LjA5NCA3LjkxNlptOS4wNTYgMzYuNDY3Yy01LjAzOCAwLTkuNzE2LTEuNjgtMTMuNjc1LTQuNjc4bDIzLjYzMS0xMy42NzZjMS40MzktLjgzOSAyLjE1OS0yLjAzOCAyLjE1OS0zLjcxOFY4NS44NjNsOS45NTYgNS43NTdjLjg0LjQ4IDEuMiAxLjIgMS4yIDIuMTZ2MjYuMzg5YzAgMTIuODM1LTkuOTU3IDIyLjU1Mi0yMy4yNyAyMi41NTJ2LjAwMVptLTI4LjQzLTI2Ljc1TDQ3LjcyIDEwMi43NzhjLTYuNTk5LTMuODQtMTEuMDM2LTExLjk5Ni0xMS4wMzYtMTkuOTEzIDAtOS4yMzYgNS41MTgtMTcuNTEzIDE0LjAzNC0yMC45OTJ2MjcuMzVjMCAxLjY4LjcyIDIuODc5IDIuMTYgMy43MThsMjkuOTg5IDE3LjM5My05LjgzNyA1LjYzOGMtLjg0LjQ4LTEuNTYuNDgtMi4zOTkgMFptLTEuMzE4IDE5LjY3M2MtMTMuNTU1IDAtMjMuNTEyLTEwLjE5Ni0yMy41MTItMjIuNzkyIDAtLjk1OS4xMi0xLjkxOS4yNC0yLjg3OWwyMy42MyAxMy42NzVjMS40NC44NCAyLjg4Ljg0IDQuMzIgMGwzMC4xMDgtMTcuMzkydjExLjM5NWMwIC45Ni0uMzYxIDEuNjgtMS4yIDIuMTZsLTIyLjkxMiAxMy4xOTRjLTMuMTE5IDEuOC02LjgzNyAyLjYzOS0xMC42NzUgMi42MzlabTI5Ljc0OCAxNC4yNzRjMTQuNTE1IDAgMjYuNjMtMTAuMzE2IDI5LjM5LTIzLjk5MSAxMy40MzQtMy40NzkgMjIuMDcxLTE2LjA3NCAyMi4wNzEtMjguOTEgMC04LjM5Ni0zLjU5OC0xNi41NTMtMTAuMDc2LTIyLjQzLjYtMi41Mi45Ni01LjAzOS45Ni03LjU1NyAwLTE3LjE1My0xMy45MTUtMjkuOTktMjkuOTg5LTI5Ljk5LTMuMjM5IDAtNi4zNTguNDgtOS40NzcgMS41Ni01LjM5OC01LjI3OC0xMi44MzUtOC42MzctMjAuOTkyLTguNjM3LTE0LjUxNSAwLTI2LjYzIDEwLjMxNi0yOS4zOSAyMy45OTEtMTMuNDM0IDMuNDgtMjIuMDcgMTYuMDc0LTIyLjA3IDI4LjkxIDAgOC4zOTYgMy41OTggMTYuNTUzIDEwLjA3NSAyMi40MzEtLjYgMi41MTktLjk2IDUuMDM4LS45NiA3LjU1NiAwIDE3LjE1NCAxMy45MTUgMjkuOTg5IDI5Ljk5IDI5Ljk4OSAzLjIzOCAwIDYuMzU3LS40NzkgOS40NzYtMS41NTkgNS4zOTcgNS4yNzggMTIuODM1IDguNjM3IDIwLjk5MiA4LjYzN1oiLz48L3N2Zz4=" alt=""> **Codex** | Run `codex` in a terminal, or open the Codex panel in your editor, and paste. |
| <img src="https://img.shields.io/badge/-000000?style=flat-square&logo=cursor&logoColor=white" alt=""> **Cursor** | Open the Agent chat and paste. |
| <img src="https://img.shields.io/badge/-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt=""> **Gemini CLI** | Run `gemini` in a terminal and paste. Google said free-tier and Google One users would move to Antigravity CLI on 18 June 2026; see [mcp/gemini-cli](mcp/gemini-cli/). |
| <img src="https://img.shields.io/badge/-000000?style=flat-square&logo=githubcopilot&logoColor=white" alt=""> **GitHub Copilot** | In VS Code, open Chat, switch to **Agent** mode and paste. |
| <img src="https://img.shields.io/badge/-0B100F?style=flat-square&logo=windsurf&logoColor=white" alt=""> **Windsurf** | Open the agent chat (Cascade, now Devin Local) and paste. |

## What you can set up

**APIs with a key** (public data, free, no billing):

| | API | What it's for | Free allowance (29 Nov 2026) |
|---|---|---|---|
| <img src="https://img.shields.io/badge/-4285F4?style=flat-square&logo=googlechrome&logoColor=white" alt=""> | Chrome UX Report, with CrUX History | Core Web Vitals field data, 40 weeks of history | 150 queries a minute per project; can't be bought up |
| <img src="https://img.shields.io/badge/-F44B21?style=flat-square&logo=pagespeedinsights&logoColor=white" alt=""> | PageSpeed Insights | Lighthouse lab tests | no figure published |
| <img src="https://img.shields.io/badge/-FF0000?style=flat-square&logo=youtube&logoColor=white" alt=""> | YouTube Data v3 | public video and channel details | 10,000 units a day, plus 100 searches |
| <img src="https://img.shields.io/badge/-4285F4?style=flat-square&logo=google&logoColor=white" alt=""> | Knowledge Graph Search | how Google describes a brand or person | 100,000 calls a day |

**APIs with a sign-in** (data that belongs to someone):

| | API | What it's for | Free allowance (29 Nov 2026) |
|---|---|---|---|
| <img src="https://img.shields.io/badge/-458CF5?style=flat-square&logo=googlesearchconsole&logoColor=white" alt=""> | Search Console | clicks, impressions, queries, URL Inspection | free; 1,200 requests a minute per site |
| <img src="https://img.shields.io/badge/-E37400?style=flat-square&logo=googleanalytics&logoColor=white" alt=""> | Google Analytics (GA4) Data and Admin | GA4 reports, accounts and properties | 200,000 tokens a day per property |
| <img src="https://img.shields.io/badge/-669DF6?style=flat-square&logo=googlebigquery&logoColor=white" alt=""> | BigQuery | Search Console bulk export, GA4 export, SQL | 1 TiB of queries and 10 GiB of storage a month |
| <img src="https://img.shields.io/badge/-4285F4?style=flat-square&logo=google&logoColor=white" alt=""> | Merchant API | Merchant Center products and accounts | no figure published |
| <img src="https://img.shields.io/badge/-4285F4?style=flat-square&logo=google&logoColor=white" alt=""> | Business Profile | locations and reviews | needs Google's approval first |

Sources, billing notes and the small print for each: [docs/apis.md](docs/apis.md).

**Official Google MCP servers** (tools for your agent), with config for every agent above in [mcp/](mcp/README.md):

| | Server | What your agent can do with it |
|---|---|---|
| <img src="https://img.shields.io/badge/-4285F4?style=flat-square&logo=googlechrome&logoColor=white" alt=""> | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | open pages in Chrome, record performance traces, read network requests and the console |
| <img src="https://img.shields.io/badge/-E37400?style=flat-square&logo=googleanalytics&logoColor=white" alt=""> | [Google Analytics MCP](https://github.com/googleanalytics/google-analytics-mcp) | run GA4 reports, read property settings (read-only) |
| <img src="https://img.shields.io/badge/-4285F4?style=flat-square&logo=googleads&logoColor=white" alt=""> | [Google Ads MCP](https://github.com/googleads/google-ads-mcp) | query Google Ads accounts (we set it up read-only) |
| <img src="https://img.shields.io/badge/-669DF6?style=flat-square&logo=googlebigquery&logoColor=white" alt=""> | BigQuery: [MCP Toolbox](https://github.com/googleapis/mcp-toolbox) locally, or [Google's remote server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp) | list tables and run SQL (we set it up read-only, with a 10 GiB scan cap) |

Search Console has no official MCP server. To give your agent Search Console data, use the API, or the bulk export to
BigQuery plus the BigQuery server.

## What gets installed

- For the APIs: nothing. The two scripts need Python 3.10 or later and nothing else.
- Files: `.env` in this folder, which holds your keys and is git-ignored. Your agent's MCP config, only for the
  servers you pick and only after you approve each one.
- MCP servers, if you pick them, download the first time they start: `chrome-devtools-mcp` and
  `@toolbox-sdk/server` from npm (needs Node.js), `analytics-mcp` and `google-ads-mcp` through pipx (needs Python).

## Privacy

- Your keys stay on your machine, in `.env`. You type them into a hidden prompt (`scripts/save_key.py`), so they
  never appear on screen, in the chat or in your shell history. The check script sends each key to Google in a header,
  not in a web address, and never prints it.
- The agent never asks for your Google password. You sign in to Google in your own browser.
- Nothing is sent to Alchemy. The only network calls go to Google.
- The MCP servers are Google's, and each has its own notes (Chrome DevTools MCP sends usage statistics to Google
  unless you opt out, for example). They're listed in [mcp/README.md](mcp/README.md).

## Do it by hand

```bash
git clone https://github.com/Alchemy-EMEA/google-seo-apis && cd google-seo-apis
python3 scripts/save_key.py CRUX_API_KEY     # paste the key at the hidden prompt
python3 scripts/check_keys.py                # one small request per key: OK, or what to fix
python3 scripts/check_keys.py --signin       # optional: try the sign-in APIs with gcloud's credentials
```

[AGENTS.md](AGENTS.md) has every step, with the console links, in the order to do them.

## Guides

Alchemy's two guides go through the console screen by screen (both go live later, so the links may not work yet):

- [How to set up Google Cloud for free Google APIs, step by step](https://discoveralchemy.com/insights/google-cloud-api-setup)
- [Search Console bulk export to BigQuery](https://discoveralchemy.com/insights/search-console-bulk-export-bigquery)

This repo is the companion to [cwv-workflow](https://github.com/Alchemy-EMEA/cwv-workflow), our Core Web Vitals tool,
and uses the same key names (`CRUX_API_KEY`, `PSI_API_KEY`, `GOOGLE_API_KEY`).

## Tests

```bash
pip install pytest ruff
pytest -q && ruff check .
```

The tests use mocked replies, so they need no keys and make no network calls.

## Licence

MIT. See [LICENSE](LICENSE). Product names and logos belong to their owners and are shown only to say which tools
this works with. This project isn't made or endorsed by Google, Anthropic, OpenAI, Cursor, GitHub or Windsurf.
