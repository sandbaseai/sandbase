# StreetEasy API: 3 endpoints with pricing and code examples

Call 3 StreetEasy endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`streeteasy/building`](../models/streeteasy/building.md) | Who manages a NYC building, its leasing office, and which rental units are available there now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=streeteasy%2Fbuilding#inspect) |
| [`streeteasy/rental-listing`](../models/streeteasy/rental-listing.md) | Details for a known rental: a streeteasy.com/building/<building>/<unit> or /rental/<id> URL, or a listing_id from rental_search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=streeteasy%2Frental-listing#inspect) |
| [`streeteasy/rental-search`](../models/streeteasy/rental-search.md) | Find or monitor rental units in a NYC area or building with filters; page through every result for a daily unit-level availability snapshot. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=streeteasy%2Frental-search#inspect) |

## Quick start

[Preview `streeteasy/building` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=streeteasy%2Fbuilding) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "streeteasy/building", "building": "the-eugene"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
