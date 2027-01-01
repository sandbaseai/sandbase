# Hipcamp API: 7 endpoints with pricing and code examples

Call 7 Hipcamp endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hipcamp/autocomplete`](../models/hipcamp/autocomplete.md) | Turn a place name into coordinates for search_lands, or find a land or public campground by name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fautocomplete#inspect) |
| [`hipcamp/land`](../models/hipcamp/land.md) | After search_lands or a pasted hipcamp.com/land URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fland#inspect) |
| [`hipcamp/land-calendar`](../models/hipcamp/land-calendar.md) | Calendar view of what is already booked or closed for a land or a single site. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fland-calendar#inspect) |
| [`hipcamp/land-reviews`](../models/hipcamp/land-reviews.md) | Read reviews for a land from search_lands or land; pass next_cursor to continue. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fland-reviews#inspect) |
| [`hipcamp/land-sites`](../models/hipcamp/land-sites.md) | Dated availability check and price breakdown for a land found by search_lands or land. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fland-sites#inspect) |
| [`hipcamp/public-campground-availability`](../models/hipcamp/public-campground-availability.md) | After autocomplete returns a campground_public result; pass its numeric id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fpublic-campground-availability#inspect) |
| [`hipcamp/search-lands`](../models/hipcamp/search-lands.md) | Start here to find lands near a place; use autocomplete first to turn a place name into coordinates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hipcamp%2Fsearch-lands#inspect) |

## Quick start

[Preview `hipcamp/autocomplete` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hipcamp%2Fautocomplete) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hipcamp/autocomplete", "term": "Yosemite"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
