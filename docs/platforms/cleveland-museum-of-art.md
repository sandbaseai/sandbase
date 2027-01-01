# Cleveland Museum of Art API: 4 endpoints with pricing and code examples

Call 4 Cleveland Museum of Art endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`clevelandart/get-artwork`](../models/clevelandart/get-artwork.md) | Retrieve full metadata and image URLs for a specific artwork ID. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=clevelandart%2Fget-artwork#inspect) |
| [`clevelandart/search-artworks`](../models/clevelandart/search-artworks.md) | Discover artworks by an artist, period, medium, or department, then call get_artwork with an ID for full provenance, tombstone, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=clevelandart%2Fsearch-artworks#inspect) |
| [`clevelandart/search-creators`](../models/clevelandart/search-creators.md) | Find artist biographies, nationalities, and lifespans in the Cleveland Museum of Art collection. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=clevelandart%2Fsearch-creators#inspect) |
| [`clevelandart/search-exhibitions`](../models/clevelandart/search-exhibitions.md) | Find past or current exhibitions with opening/closing dates, organizer, and venues. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=clevelandart%2Fsearch-exhibitions#inspect) |

## Quick start

[Preview `clevelandart/get-artwork` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=clevelandart%2Fget-artwork) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clevelandart/get-artwork", "id": 94979}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
