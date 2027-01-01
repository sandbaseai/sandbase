# Press Information Bureau India API: 3 endpoints with pricing and code examples

Call 3 Press Information Bureau India endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pib-gov-in/get-release`](../models/pib-gov-in/get-release.md) | Get full PIB India press release details, including title, ministry, timestamp, and text, using a release ID with optional language and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pib-gov-in%2Fget-release#inspect) |
| [`pib-gov-in/get-rss-feed`](../models/pib-gov-in/get-rss-feed.md) | To poll the lightweight PIB XML/RSS feed for the latest press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pib-gov-in%2Fget-rss-feed#inspect) |
| [`pib-gov-in/list-releases`](../models/pib-gov-in/list-releases.md) | To browse or filter Government of India press releases from PIB Delhi, National or regional PIB offices, for the latest day or a given date. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pib-gov-in%2Flist-releases#inspect) |

## Quick start

[Preview `pib-gov-in/get-release` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pib-gov-in%2Fget-release) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pib-gov-in/get-release", "prid": "2079998"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
