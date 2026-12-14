# Claude Help Center API: 5 endpoints with pricing and code examples

Call 5 Claude Help Center endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`claude-help/get-article`](../models/claude-help/get-article.md) | To read a Claude Help Center article: plan and billing rules, usage and length limits, account and data controls, Team and Enterprise… | about $0.01 per call |
| [`claude-help/list-articles`](../models/claude-help/list-articles.md) | To browse one area of the Claude Help Center, for example all Team and Enterprise plan articles or all Claude Code articles, before… | about $0.01 per call |
| [`claude-help/list-collections`](../models/claude-help/list-collections.md) | To see how the Claude Help Center is organized (Claude, Pro and Max plans, Team and Enterprise, Claude Code, API and Console, privacy and… | about $0.01 per call |
| [`claude-help/release-notes`](../models/claude-help/release-notes.md) | To answer what changed in Claude and when: new features, model launches and plan changes since a date, or the latest release notes. | about $0.01 per call |
| [`claude-help/search-articles`](../models/claude-help/search-articles.md) | To find the Claude Help Center article that answers a question about Claude plans and what they include, billing, seats, promotional or… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/get-article"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
