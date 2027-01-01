# NBER Working Papers API: 3 endpoints with pricing and code examples

Call 3 NBER Working Papers endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nber/get-paper`](../models/nber/get-paper.md) | Get bibliographic metadata for an NBER working paper using a paper ID or URL. Retrieve titles, abstracts, author lists, DOIs, and source… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nber%2Fget-paper#inspect) |
| [`nber/search-papers`](../models/nber/search-papers.md) | Finding National Bureau of Economic Research working papers on economics, finance, or policy topics. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nber%2Fsearch-papers#inspect) |
| [`nber/search-publications`](../models/nber/search-publications.md) | Searching NBER conference volumes, books, book chapters, or research videos. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nber%2Fsearch-publications#inspect) |

## Quick start

[Preview `nber/get-paper` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nber%2Fget-paper) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nber/get-paper", "paper_id": "w36106"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
