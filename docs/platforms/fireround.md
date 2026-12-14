# Fireround API: 9 endpoints with pricing and code examples

Call 9 Fireround endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`fireround/companies-profile`](../models/fireround/companies-profile.md) | One recently funded startup's profile and venture funding, when Fireround holds it: its headquarters (location), its sector, what the… | about $0.01 per call |
| [`fireround/companies-rounds`](../models/fireround/companies-rounds.md) | Every funding round Fireround holds for one recently funded startup, as full round records, newest first: each with amount, valuation,… | about $0.01 per call |
| [`fireround/companies-search`](../models/fireround/companies-search.md) | Find startups and other venture-backed private companies by sector, stage, location (headquarters city or country), what the company does,… | about $0.01 per call |
| [`fireround/investors-profile`](../models/fireround/investors-profile.md) | One investor's track record on Fireround, which covers rounds from 2026 onward: the rounds it led and joined, the sectors and stages it… | about $0.01 per call |
| [`fireround/investors-search`](../models/fireround/investors-search.md) | Find a venture investor or fund by name, or list the investors with the most rounds on record: how many rounds a firm led and joined and… | about $0.01 per call |
| [`fireround/investors-top`](../models/fireround/investors-top.md) | Rank the investors that led the most startup funding rounds this week, this month or this quarter, overall or in one sector or stage:… | about $0.01 per call |
| [`fireround/news-latest`](../models/fireround/news-latest.md) | The latest startup funding news: articles from press and newswires about the rounds Fireround tracks, newest first, each with its… | about $0.01 per call |
| [`fireround/rounds-search`](../models/fireround/rounds-search.md) | Search startup funding rounds: the latest rounds, the biggest rounds, and rounds by stage, sector, investor, date or size across venture… | about $0.01 per call |
| [`fireround/rounds-trending`](../models/fireround/rounds-trending.md) | The funding rounds first seen in the last three days that are being discussed most, ranked by distinct people posting about them on X,… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fireround/companies-profile", "id": "supabase.com"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
