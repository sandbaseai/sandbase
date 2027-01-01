# Events API: 1 endpoints with pricing and code examples

Call 1 Events endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`firecrawl-events/search`](../models/firecrawl-events/search.md) | Find upcoming events in a place: concerts, sports, theatre, comedy, festivals, nightlife and family events, with title, date, start time,… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=firecrawl-events%2Fsearch#inspect) |

## Quick start

[Preview `firecrawl-events/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=firecrawl-events%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl-events/search", "query": "concerts in Austin this weekend"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
