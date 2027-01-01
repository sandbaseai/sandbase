# Dutch Official Gazette API: 2 endpoints with pricing and code examples

Call 2 Dutch Official Gazette endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`officielebekendmakingen-nl/get-publication`](../models/officielebekendmakingen-nl/get-publication.md) | Reading the full official text and metadata of a Staatsblad, Staatscourant, Tractatenblad, Gemeenteblad, or Kamerstuk publication. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=officielebekendmakingen-nl%2Fget-publication#inspect) |
| [`officielebekendmakingen-nl/search-publications`](../models/officielebekendmakingen-nl/search-publications.md) | Searching Dutch laws, royal decrees, ministerial orders, parliamentary papers, or municipal notices on officielebekendmakingen.nl. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=officielebekendmakingen-nl%2Fsearch-publications#inspect) |

## Quick start

[Preview `officielebekendmakingen-nl/get-publication` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=officielebekendmakingen-nl%2Fget-publication) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "officielebekendmakingen-nl/get-publication", "url": "https://zoek.officielebekendmakingen.nl/stb-2024-1.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
