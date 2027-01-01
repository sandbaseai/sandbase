# OpenGameArt.org API: 6 endpoints with pricing and code examples

Call 6 OpenGameArt.org endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`opengameart/get-art`](../models/opengameart/get-art.md) | After search_art or list_latest, to read the license metadata and files of an asset. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opengameart%2Fget-art#inspect) |
| [`opengameart/get-collection`](../models/opengameart/get-collection.md) | After list_collections, or when get_art reports the collections an asset belongs to. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opengameart%2Fget-collection#inspect) |
| [`opengameart/list-collections`](../models/opengameart/list-collections.md) | To discover curated packs of related assets; follow with get_collection. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opengameart%2Flist-collections#inspect) |
| [`opengameart/list-latest`](../models/opengameart/list-latest.md) | To monitor new uploads or browse recent assets without a query. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opengameart%2Flist-latest#inspect) |
| [`opengameart/search-art`](../models/opengameart/search-art.md) | Start here to discover assets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opengameart%2Fsearch-art#inspect) |
| [`opengameart/suggest-tags`](../models/opengameart/suggest-tags.md) | Before a tag-filtered search_art, to find the exact tag spelling the site uses. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=opengameart%2Fsuggest-tags#inspect) |

## Quick start

[Preview `opengameart/get-art` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=opengameart%2Fget-art) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "opengameart/get-art", "slug": "radiant-sky"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
