# Pracuj.pl API: 5 endpoints with pricing and code examples

Call 5 Pracuj.pl endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pracuj-pl/dictionary`](../models/pracuj-pl/dictionary.md) | To resolve the ids and codes returned by `facets` or accepted by `search_offers` to their labels, or to browse the site's category tree. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pracuj-pl%2Fdictionary#inspect) |
| [`pracuj-pl/facets`](../models/pracuj-pl/facets.md) | To see how a search splits by category, seniority, contract type, schedule or work mode before filtering, or to pick filter ids for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pracuj-pl%2Ffacets#inspect) |
| [`pracuj-pl/get-offer`](../models/pracuj-pl/get-offer.md) | After `search_offers`, or when given an offer id or a pracuj.pl/praca/...,oferta,{id} URL, to check whether an offer is still live and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pracuj-pl%2Fget-offer#inspect) |
| [`pracuj-pl/search-offers`](../models/pracuj-pl/search-offers.md) | Start here to find offers and their offer_id values; pass the same criteria with the next page number to paginate. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pracuj-pl%2Fsearch-offers#inspect) |
| [`pracuj-pl/suggest`](../models/pracuj-pl/suggest.md) | To turn a partial or misspelled keyword into the site's canonical job title or skill, or to find the exact city name before searching. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pracuj-pl%2Fsuggest#inspect) |

## Quick start

[Preview `pracuj-pl/dictionary` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pracuj-pl%2Fdictionary) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pracuj-pl/dictionary", "name": "categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
