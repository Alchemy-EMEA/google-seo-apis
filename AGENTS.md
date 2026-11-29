# Instructions for coding agents

You are helping someone set up the free Google APIs and the official Google MCP servers they need for SEO work. Read
this whole file before you run anything. The README explains the repo for people; this file tells you how to walk
them through it. Facts about each API (free allowance, key or sign-in, billing) are in [docs/apis.md](docs/apis.md);
MCP server details and sources are in [mcp/README.md](mcp/README.md). Don't state a quota or price from memory: use
those files, which cite Google's pages.

## Ground rules (never break these)

- **You never see a secret.** Never ask the user to paste an API key, password, client secret, refresh token or key
  file into the chat. Never run a command whose output contains one (no `cat .env`, no `gcloud services api-keys
  get-key-string`, no `gcloud auth print-access-token`, no `gcloud services api-keys create`, which prints the new
  key). If a secret appears in your context by accident, tell the user to rotate it.
- **The user clicks.** Anything that creates or switches on something in their Google account (a project, an API, a
  key, an OAuth client) is their click in the Google Cloud console. Give them the exact console URL for each step.
  The one exception is the optional gcloud path (step 3), and only if they choose it: then you may run
  `gcloud projects create`, `gcloud services enable` and `gcloud auth application-default login`, each only after
  they say yes to that exact command. None of these prints a secret. Keys and OAuth clients are always the user's
  own click or their own terminal.
- **Keys go in through a hidden prompt.** The user runs `python3 scripts/save_key.py NAME` in their own terminal
  window, not through you, and pastes the key there. It writes `.env` (git-ignored, mode 600).
- **Never commit** `.env`, key files, OAuth client JSON or credentials. Don't move `.env` out of `.gitignore`.
- **Ask before** writing to any agent config file outside this folder, and show the user what you'll add.
- Read-only access wherever there's a choice (scopes, MCP flags, tool lists).

## 1. Tell the user what will happen

Say this in plain words and wait for a go-ahead:

- Nothing is installed for the API setup itself. The scripts need Python 3.10+ and nothing else.
- Files written: `.env` in this folder (git-ignored), only when they run `save_key.py`; and, if they want MCP servers,
  entries in their coding agent's MCP config, after they approve each one.
- Network calls go only to Google: the console pages they open, and one small test request per key from
  `scripts/check_keys.py`. Nothing goes to Alchemy or anyone else.
- MCP servers, if chosen, download on first start: `chrome-devtools-mcp` (npm), `@toolbox-sdk/server` (npm),
  `analytics-mcp` (PyPI, through pipx) and `google-ads-mcp` (from GitHub, through pipx).

## 2. Ask what they need (the menu)

Show this list and ask them to pick by number. If they're unsure, suggest 1, 2 and 10: that's what Core Web Vitals
work needs (and what [cwv-workflow](https://github.com/Alchemy-EMEA/cwv-workflow) uses).

**APIs with a key** (public data; free, no billing)

1. Chrome UX Report API: Core Web Vitals field data, and 40 weeks of history → `CRUX_API_KEY`
2. PageSpeed Insights API: Lighthouse lab tests → `PSI_API_KEY`
3. YouTube Data API v3: public video and channel details → `YOUTUBE_API_KEY`
4. Knowledge Graph Search API: how Google describes a brand or person → `KG_API_KEY`

**APIs with a sign-in** (data that belongs to someone)

5. Search Console API: clicks, impressions, queries, URL Inspection
6. Google Analytics (GA4): Data API for reports, Admin API for accounts and properties
7. BigQuery: including the Search Console bulk data export (needs billing for the export)
8. Merchant API: Merchant Center products and accounts
9. Business Profile APIs: needs Google's approval first, which takes time

**Official Google MCP servers** (tools for you, the agent)

10. Chrome DevTools MCP: Chrome traces, network, console, Lighthouse. No Google Cloud needed
11. Google Analytics MCP: GA4 reports (needs 6)
12. Google Ads MCP: read-only queries of Google Ads accounts
13. BigQuery MCP: local through MCP Toolbox, or Google's remote endpoint (needs 7)

Also confirm which coding agent this config is for. If you are that agent, say so and use your own config.

Search Console has no official MCP server. If they ask for one, explain the two options in [mcp/README.md](mcp/README.md)
(the API from scripts, or the bulk export to BigQuery plus the BigQuery MCP server).

## 3. Console or gcloud?

Check whether the Google Cloud CLI is installed and signed in. These print no secrets:

```bash
gcloud --version
gcloud auth list --format="value(account)"
gcloud config get-value project
```

- **gcloud present and signed in:** offer to create the project and enable APIs with `gcloud`, showing each command
  first. Keys and OAuth clients are still made in the console (or by the user in their own terminal), because the
  commands that make them print secrets.
- **No gcloud:** use the console path. Don't install gcloud unless they ask; it's optional.

## 4. Project

One project for this kind of work, separate from anything else their company runs on Google Cloud. Ask them for a
project ID (6 to 30 characters, lowercase letters, digits and hyphens, starting with a letter; it can't be changed).

- Console: <https://console.cloud.google.com/projectcreate>, name it, click **Create**.
- gcloud: `gcloud projects create PROJECT_ID --name="SEO data"` then `gcloud config set project PROJECT_ID`.

Billing: none of the key APIs (1 to 4) needs billing. BigQuery works without billing in the sandbox (tables expire
after 60 days); the Search Console bulk export needs billing. See [docs/apis.md](docs/apis.md).

## 5. Enable the APIs they picked

Console link pattern: `https://console.cloud.google.com/apis/library/SERVICE?project=PROJECT_ID`. They click
**Enable**. gcloud: `gcloud services enable SERVICE [SERVICE ...]`.

| Choice | Service |
|---|---|
| 1 Chrome UX Report | `chromeuxreport.googleapis.com` |
| 2 PageSpeed Insights | `pagespeedonline.googleapis.com` |
| 3 YouTube Data | `youtube.googleapis.com` |
| 4 Knowledge Graph Search | `kgsearch.googleapis.com` |
| 5 Search Console | `searchconsole.googleapis.com` |
| 6, 11 Google Analytics | `analyticsdata.googleapis.com` and `analyticsadmin.googleapis.com` |
| 7, 13 BigQuery | `bigquery.googleapis.com` |
| 8 Merchant API | `merchantapi.googleapis.com` |
| 9 Business Profile | `mybusinessaccountmanagement.googleapis.com` (after approval; others as needed) |
| 12 Google Ads MCP | `googleads.googleapis.com` |

## 6. Create and restrict a key (choices 1 to 4)

The user does this in the console:

1. Open <https://console.cloud.google.com/apis/credentials?project=PROJECT_ID>, click **Create credentials**, choose
   **API key**.
2. Restrict it. Under **API restrictions** choose **Restrict key** and tick only the APIs this key is for. Under
   **Application restrictions**: **IP addresses** if the script runs on a machine with a fixed address; otherwise
   leave it, because the API restriction is the one that matters on a laptop. Not **Websites**: scripts send no website.
3. Save. Recommend one key per tool (for example one for CrUX and PageSpeed, one for YouTube), so a leak means
   replacing one key. One key in `GOOGLE_API_KEY` for everything also works.

If they'd rather use gcloud, give them this to run **in their own terminal** (it prints the key, so not through you):

```bash
gcloud services api-keys create --display-name="seo crux and psi" \
  --api-target=service=chromeuxreport.googleapis.com \
  --api-target=service=pagespeedonline.googleapis.com
```

## 7. Save each key (the user, in their own terminal)

Ask them to open a separate terminal window in this folder and run, once per key:

```bash
python3 scripts/save_key.py CRUX_API_KEY
```

It asks for the key at a hidden prompt and writes `.env`. (In Claude Code, don't suggest the `!` prefix: that runs
inside the session, and a hidden prompt needs a real terminal.) Names it accepts: `CRUX_API_KEY`, `PSI_API_KEY`,
`GOOGLE_API_KEY`, `YOUTUBE_API_KEY`, `KG_API_KEY`. Or they can copy `.env.example` to `.env` and fill it in their
editor. Never open `.env` yourself.

## 8. Check the keys

You can run this; it never prints a key:

```bash
python3 scripts/check_keys.py
```

Each key gets one small request (CrUX for `https://web.dev`, PageSpeed for `https://example.com`, which takes up to a
minute, a public YouTube video, and a Knowledge Graph search for "Google"). Read the output to the user in plain words
and fix one thing at a time:

- "isn't switched on": enable that API in the **same project as the key** (step 5), wait a minute, re-run.
- "API restrictions leave this API out": edit the key's API restrictions to add it.
- "restricted to websites" or "IP addresses": change the application restriction (step 6).
- "doesn't recognise this key": it was copied short; save it again with `save_key.py`.
- quota or rate messages: wait, or check the API's **Quotas** page in the console.

## 9. Sign-in APIs (choices 5 to 9, and MCP servers 11 to 13)

Explain the difference: a key says which project is asking; these APIs need to know which person or account is
asking and that it has access. Two routes; offer the first unless they need unattended scripts.

**A. Sign in as yourself with Application Default Credentials (ADC).** This is what the Google Analytics and Google
Ads MCP servers' READMEs use. Google blocks gcloud's built-in sign-in for some of these scopes, so the user makes their
own OAuth client:

1. Consent screen: <https://console.cloud.google.com/auth/overview?project=PROJECT_ID> (app name, support email,
   audience). If the audience is **External** and the app stays in **Testing**, add their own Google account as a
   test user, and know that refresh tokens then expire after 7 days.
2. Client: <https://console.cloud.google.com/auth/clients/create?project=PROJECT_ID>, type **Desktop app**, **Create**,
   then **Download JSON**. Save it outside this folder, for example `~/.config/google-seo-apis/client.json`.
3. The user signs in. Build the command with only the scopes for their choices, always with `cloud-platform`. It opens
   a browser where they sign in to Google; you never see the password. Ask them to run it, or run it for them if they
   prefer (it prints only a file path):

   ```bash
   gcloud auth application-default login \
     --client-id-file="$HOME/.config/google-seo-apis/client.json" \
     --scopes=https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/webmasters.readonly,https://www.googleapis.com/auth/analytics.readonly
   gcloud auth application-default set-quota-project PROJECT_ID
   ```

   Scopes: Search Console `webmasters.readonly`; GA4 `analytics.readonly`; BigQuery `bigquery.readonly` (or
   `bigquery` for the remote MCP server); Merchant `content`; Business Profile `business.manage`; Google Ads
   `adwords`. All start `https://www.googleapis.com/auth/`.
4. Note the path printed after "Credentials saved to file:". That's `PATH_TO_CREDENTIALS_JSON` for the MCP configs.
   Put `GOOGLE_CLOUD_PROJECT=PROJECT_ID` in `.env` (not a secret, so you may write that line yourself).
5. Check, read-only (lists counts of sites, accounts and projects; prints no names and no token):

   ```bash
   python3 scripts/check_keys.py --signin
   ```

**B. Service account** (for unattended scripts). Point them to the "What if an API key isn't enough?" section of
Alchemy's guide (see README) and [docs/apis.md](docs/apis.md): Google calls key files a risk, newer organisations
block them by default, and the account's email has to be added to Search Console (**Settings > Users and
permissions**) or GA4 (**Admin > Property access management**) like a colleague. They download the key file
themselves and keep it outside this folder.

Per API:

- **Search Console**: the account they sign in with must have access to the property in Search Console.
- **GA4**: the account needs access to the property. Reports go through the Data API, account lists through Admin.
- **BigQuery**: for the bulk export, follow Alchemy's bulk export guide (README links) or Google's
  [setup page](https://support.google.com/webmasters/answer/12917675). It needs billing and a dataset whose name
  starts with `searchconsole`.
- **Merchant API**: no API keys. They register the Cloud project with Merchant Center once (`registerGcp`, Admin
  access needed): [authorization overview](https://developers.google.com/merchant/api/guides/authorization/overview).
- **Business Profile**: they must apply first ([prerequisites](https://developers.google.com/my-business/content/prereqs)).
  Until Google approves, the quota page shows 0 requests a minute. Don't spend time on sign-in until then.

## 10. MCP servers (choices 10 to 13)

For each server they chose: check its prerequisites, then add it to their agent's config from the right folder in
[mcp/](mcp/README.md). Prefer the agent's own command where one exists (`claude mcp add`, `codex mcp add`,
`gemini mcp add`); otherwise merge only the chosen entries into the config file, keeping everything already there.
Use user scope (all projects) unless they ask for one project, so paths don't end up in a repo. Replace
`PATH_TO_CREDENTIALS_JSON`, `YOUR_PROJECT_ID` and `ABSOLUTE_PATH_TO_THIS_REPO` (this folder's absolute path).

| Server | Check first |
|---|---|
| 10 Chrome DevTools | `node --version` (LTS) and Chrome installed. Tell them about usage statistics and CrUX lookups and ask whether to add `--no-usage-statistics` and `--no-performance-crux` to its args (mcp/README.md). |
| 11 Google Analytics | `pipx --version`; Admin and Data APIs enabled; ADC with `analytics.readonly`. Don't add `--allow-write`. |
| 12 Google Ads | `python3 --version` (3.11+), `pipx --version`; Google Ads API enabled; ADC with `adwords`. Keep `GOOGLE_ADS_MCP_TOOLS_CONFIG` pointing at `mcp/google-ads/tools_config.readonly.yaml`. Ask for `GOOGLE_ADS_LOGIN_CUSTOMER_ID` if they use a manager account. |
| 13 BigQuery local | `node --version`; BigQuery API; ADC; role BigQuery User. Keep `BIGQUERY_READONLY=true` and the 10 GiB `BIGQUERY_MAXIMUM_BYTES_BILLED` cap unless they ask to change them. |
| 13 BigQuery remote | Roles MCP Tool User, BigQuery Job User, BigQuery Data Viewer; an OAuth client as the agent's section in mcp/ describes. Offer local first: it's simpler. |

After adding: tell them to restart the agent (or run `/mcp`) and try one prompt, for example "Check the performance
of https://developers.chrome.com" for Chrome DevTools, or "what can the analytics-mcp server do?". The first start
downloads the server and can be slow.

## How to explain things

- Plain words, one step at a time, and say what each click does before they click it.
- "Free" means within Google's limits; quote the figure from [docs/apis.md](docs/apis.md) with its date.
- If a console screen doesn't match your description, ask what they see; Google moves things around.
- Say how sure you are. If a check fails twice for the same reason, stop and explain rather than trying variations.

## Don't

- Handle, print, log or commit any secret (see Ground rules).
- Create keys, clients or service accounts on the user's behalf, or change IAM roles without their explicit yes.
- Enable APIs that charge for use, or switch on billing, without saying so first.
- Install third-party MCP servers as if they were Google's.
- Edit `scripts/check_keys.py` to hide a failure.
