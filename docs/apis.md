# The free Google APIs for SEO work: key or sign-in, free allowance, billing

Checked against Google's own pages on 29 November 2026. Google changes quotas and console labels, so check the
linked page before you rely on a figure. Limits are per Google Cloud project unless the row says otherwise.

## APIs that take a key (public data)

An API key says which project is asking, not who. That's enough for public data.

| API | Service to enable | Env var | Free allowance | Billing | Source |
|---|---|---|---|---|---|
| Chrome UX Report API, with CrUX History | `chromeuxreport.googleapis.com` | `CRUX_API_KEY` | 150 queries a minute per project, for both APIs together. "Offered without charge"; "it is not possible to pay for an increased quota" | none | [CrUX API](https://developer.chrome.com/docs/crux/api), [History API](https://developer.chrome.com/docs/crux/history-api) |
| PageSpeed Insights API v5 | `pagespeedonline.googleapis.com` | `PSI_API_KEY` | No figure published; the API's Quotas page in the console shows yours | no price stated | [Get started](https://developers.google.com/speed/docs/insights/v5/get-started) |
| YouTube Data API v3 | `youtube.googleapis.com` | `YOUTUBE_API_KEY` | 10,000 units a day for most endpoints, plus 100 `search.list` calls; most list reads cost 1 unit. A key reads public data only | no price stated | [Overview](https://developers.google.com/youtube/v3/getting-started) |
| Knowledge Graph Search API | `kgsearch.googleapis.com` | `KG_API_KEY` | 100,000 read calls a day per project "at no charge" | none | [Usage limits](https://developers.google.com/knowledge-graph/reference/rest/v1/usage-limits) |

`GOOGLE_API_KEY` works as a fallback for all four, the same way it does in
[cwv-workflow](https://github.com/Alchemy-EMEA/cwv-workflow). One key per tool, each restricted to its APIs, is safer.

Two notes from Google's pages. PageSpeed Insights: "We plan to discontinue including real-world data from the Chrome
User Experience Report in this API", so read field data from the CrUX API directly. Knowledge Graph Search: Google
points new users to Cloud Enterprise Knowledge Graph and says the API is "not suitable for use as a production-critical
service", so keep it for spot checks.

## APIs that need a sign-in (data that belongs to someone)

These need OAuth 2.0 (sign in as yourself) or a service account (an account for a script, added to the property like
a colleague). Ask for read-only scopes where they exist.

| API | Service to enable | Read-only scope | Free allowance | Billing | Source |
|---|---|---|---|---|---|
| Search Console API | `searchconsole.googleapis.com` | `webmasters.readonly` | "All use of Google Search Console API is free of charge". Search Analytics: 1,200 queries a minute per site and per user; 30,000,000 a day and 40,000 a minute per project. URL Inspection: 2,000 a day and 600 a minute per site | none | [Authorizing](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing), [pricing](https://developers.google.com/webmaster-tools/pricing), [limits](https://developers.google.com/webmaster-tools/limits) |
| Google Analytics Data API (GA4 reports) | `analyticsdata.googleapis.com` | `analytics.readonly` | Standard property: 200,000 core tokens a day and 40,000 an hour per property, 10 concurrent requests. A request usually uses 10 tokens or fewer | no price stated | [Quotas](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas) |
| Google Analytics Admin API (accounts, properties) | `analyticsadmin.googleapis.com` | `analytics.readonly` | Needed by the Google Analytics MCP server alongside the Data API | no price stated | [Admin API](https://developers.google.com/analytics/devguides/config/admin/v1), [google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) |
| BigQuery API | `bigquery.googleapis.com` | `bigquery.readonly` | Free each month: the first 1 TiB of query data processed and the first 10 GiB of storage. On-demand queries cost $6.25 per TiB after that | billing for use above the free tier. The BigQuery sandbox needs no billing account, but its tables expire after 60 days | [Pricing](https://cloud.google.com/bigquery/pricing), [sandbox](https://docs.cloud.google.com/bigquery/docs/sandbox) |
| Merchant API (Merchant Center) | `merchantapi.googleapis.com` | `content` (no read-only scope) | No figure in the overview. "Using API keys for authentication is not supported". Register your Cloud project with your Merchant Center account once (`registerGcp`, needs Admin access) | no price stated | [Overview](https://developers.google.com/merchant/api/overview), [authorization](https://developers.google.com/merchant/api/guides/authorization/overview) |
| Business Profile APIs | `mybusinessaccountmanagement.googleapis.com` (and the other Business Profile APIs you need) | `business.manage` (no read-only scope) | Apply first, with a Business Profile verified and active for 60+ days. The quota shows 0 requests a minute until Google approves the project, and 300 a minute once it has | no price stated | [Prerequisites](https://developers.google.com/my-business/content/prereqs) |

### Search Console bulk data export to BigQuery

Search Console can write all its performance data (except anonymised queries) to BigQuery every day, without the
row limits of the reports and API. Google's setup asks for a project with billing and BigQuery enabled: "There is a
free usage level, but storage and query usage above the free quota will be charged". The export fails with "Missing
billing information" otherwise, so the sandbox won't do. Sources: [set up a bulk data export](https://support.google.com/webmasters/answer/12917675),
[about bulk data export](https://support.google.com/webmasters/answer/12918484). Alchemy's walk-through:
[Search Console bulk export to BigQuery](https://discoveralchemy.com/insights/search-console-bulk-export-bigquery)
(published later; the link may not work yet).

## Not in the free set

- **Google Ads API** (keyword search volumes, campaign data): needs a developer token from a Google Ads manager
  account ([developer token](https://developers.google.com/google-ads/api/docs/api-policy/developer-token)). The
  Google Ads MCP server is covered in [mcp/](../mcp/README.md).
- **Gemini API and Vertex AI**: charged per use beyond the Gemini API free tier
  ([pricing](https://ai.google.dev/gemini-api/docs/pricing)).

## Keys: how Google says to handle them

- Add restrictions: **API restrictions** (Restrict key, tick only the APIs it is for) and one application
  restriction type (websites, IP addresses, Android apps or iOS apps). For a script on a laptop whose address changes,
  the API restriction is the one that matters. The websites restriction is for keys used in a web page and doesn't
  suit scripts. ([Manage API keys](https://docs.cloud.google.com/docs/authentication/api-keys))
- Keys "hardcoded in source or stored in a repository" are open to theft. Keep only the keys you use, rotate them, and
  replace a leaked key straight away. Rotating makes a new key with the same restrictions; deleted keys can be restored
  within 30 days. ([Best practices](https://docs.cloud.google.com/docs/authentication/api-keys-best-practices))

## Sign-in: the traps

- While an OAuth app for outside users is in **Testing**, Google makes its refresh tokens expire after 7 days.
  Publish the app, or make it internal to your Google Workspace organisation.
  ([OAuth 2.0](https://developers.google.com/identity/protocols/oauth2))
- Google calls service account key files a security risk, and organisations created since May 2024 block them by
  default. ([Service account credentials](https://docs.cloud.google.com/iam/docs/service-account-creds))
- To give a service account access, add its email as a user: in Search Console under **Settings > Users and
  permissions**, in GA4 under **Admin > Property access management**
  ([Analytics Help](https://support.google.com/analytics/answer/9305788)).

Alchemy's step-by-step guide to the console:
[How to set up Google Cloud for free Google APIs](https://discoveralchemy.com/insights/google-cloud-api-setup)
(published later; the link may not work yet).
