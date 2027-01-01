# Nextdoor API: 3 endpoints with pricing and code examples

Call 3 Nextdoor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nextdoor/business`](../models/nextdoor/business.md) | Fetch one Nextdoor business page by its slug, with phone, email, website, and street address. | [variable (reference: $0.00242)](https://sandbaseai.github.io/cli/?model=nextdoor%2Fbusiness#inspect) |
| [`nextdoor/directory`](../models/nextdoor/directory.md) | List public directory entries including neighborhoods and areas from a specified Nextdoor city or directory URL. | [$0.002084–$0.004168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=nextdoor%2Fdirectory#inspect) |
| [`nextdoor/search`](../models/nextdoor/search.md) | Search local businesses on Nextdoor by city and category to retrieve contact details, physical addresses, and profile links. | [variable (reference: $0.0648)](https://sandbaseai.github.io/cli/?model=nextdoor%2Fsearch#inspect) |

## Quick start

[Preview `nextdoor/business` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nextdoor%2Fbusiness) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nextdoor/business", "pageSlug": "radiant-plumbing-air-conditioning-austin-tx"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
