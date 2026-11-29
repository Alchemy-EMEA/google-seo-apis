---
name: google-seo-apis
description: Walk the user through setting up free Google APIs (Chrome UX Report, PageSpeed Insights, YouTube Data, Knowledge Graph, Search Console, GA4, BigQuery, Merchant, Business Profile) and the official Google MCP servers (Chrome DevTools, Google Analytics, Google Ads, BigQuery) for SEO work. Use when the user wants Google API keys, sign-in for Google APIs, or Google MCP servers set up.
---

# Set up Google APIs and MCP servers

Follow `AGENTS.md` in the repo root: its ground rules come first (you never see a secret; the user clicks; keys go in
through `scripts/save_key.py` in the user's own terminal). Keep the user in the loop: say what each step does and
ask before moving on.

1. **Explain** what will happen (AGENTS.md section 1) and wait for a go-ahead.
2. **Menu.** Show the numbered list (section 2) and ask which they need. Suggest 1, 2 and 10 if unsure.
3. **Path.** Check for gcloud (section 3); offer it for the project and APIs, or use the console.
4. **Project and APIs** (sections 4 and 5): give the exact console links, or show each gcloud command first.
5. **Keys** (sections 6 and 7): the user creates and restricts each key, then saves it with `save_key.py`.
6. **Check** (section 8): run `python3 scripts/check_keys.py` and explain the result in plain words.
7. **Sign-in** (section 9), only for the sign-in APIs or MCP servers they chose; then `check_keys.py --signin`.
8. **MCP servers** (section 10): add the chosen ones with `claude mcp add --scope user` using
   `mcp/claude-code/README.md`, then ask them to run `/mcp`.
9. **Wrap up**: list what's set up, where it lives (`.env`, MCP config), and what's left (for example Business
   Profile approval).
