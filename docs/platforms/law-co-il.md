# law.co.il API: 4 endpoints with pricing and code examples

Call 4 law.co.il endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`law-co-il/coverage-latest-feed`](../models/law-co-il/coverage-latest-feed.md) | Poll for new rulings, news, articles or legislation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-co-il%2Fcoverage-latest-feed#inspect) |
| [`law-co-il/rulings-get-item`](../models/law-co-il/rulings-get-item.md) | Pass a card's url (or its path) from search, list_items or latest_feed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-co-il%2Frulings-get-item#inspect) |
| [`law-co-il/rulings-list-items`](../models/law-co-il/rulings-list-items.md) | List publication summaries and legal decisions from law.co.il by section. Fetch paginated entries ordered newest first with optional topic… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-co-il%2Frulings-list-items#inspect) |
| [`law-co-il/rulings-search`](../models/law-co-il/rulings-search.md) | Start here to find rulings or coverage by keyword, party name or subject in Hebrew (the rulings archive is Hebrew-only; English terms… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=law-co-il%2Frulings-search#inspect) |

## Quick start

[Preview `law-co-il/coverage-latest-feed` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=law-co-il%2Fcoverage-latest-feed) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "law-co-il/coverage-latest-feed"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
