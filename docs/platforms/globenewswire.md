# GlobeNewswire API: 2 endpoints with pricing and code examples

Call 2 GlobeNewswire endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`globenewswire/latest`](../models/globenewswire/latest.md) | Polling GlobeNewswire for new press releases, site-wide, for public companies, by subject (earnings, M&A, dividends, clinical studies,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=globenewswire%2Flatest#inspect) |
| [`globenewswire/release`](../models/globenewswire/release.md) | Pull full article text, headlines, issuing company details, categories, and UTC timestamps for any GlobeNewswire press release using its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=globenewswire%2Frelease#inspect) |

## Quick start

[Preview `globenewswire/latest` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=globenewswire%2Flatest) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "globenewswire/latest"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
