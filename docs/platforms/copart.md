# Copart API: 7 endpoints with pricing and code examples

Call 7 Copart endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`copart/auction-calendar`](../models/copart/auction-calendar.md) | To see when a yard sells next or which sales run on a date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Fauction-calendar#inspect) |
| [`copart/categories`](../models/copart/categories.md) | To see what is on sale at a glance, to get the exact vehicle-type codes and make spellings Copart uses, or to build raw_filters for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Fcategories#inspect) |
| [`copart/location`](../models/copart/location.md) | After locations, or with a lot's yard_number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Flocation#inspect) |
| [`copart/locations`](../models/copart/locations.md) | To find a yard's facility_id for location, or a yard_name for search_lots.location. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Flocations#inspect) |
| [`copart/lot`](../models/copart/lot.md) | After search_lots gave you a lot_number, or when the user pastes a copart.com/lot/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Flot#inspect) |
| [`copart/lot-images`](../models/copart/lot-images.md) | After search_lots or lot; the listing carries only one thumbnail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Flot-images#inspect) |
| [`copart/search-lots`](../models/copart/search-lots.md) | Start here to find lots and their lot_number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=copart%2Fsearch-lots#inspect) |

## Quick start

[Preview `copart/auction-calendar` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=copart%2Fauction-calendar) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "copart/auction-calendar", "facility_id": 181}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
