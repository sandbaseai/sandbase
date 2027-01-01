# AlternativeTo API: 4 endpoints with pricing and code examples

Call 4 AlternativeTo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`alternativeto/browse-software`](../models/alternativeto/browse-software.md) | Explore a category or feature across the catalog rather than alternatives to one product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alternativeto%2Fbrowse-software#inspect) |
| [`alternativeto/get-alternatives`](../models/alternativeto/get-alternatives.md) | When the user asks for alternatives to a known product; chain from search_software's url_name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alternativeto%2Fget-alternatives#inspect) |
| [`alternativeto/get-software`](../models/alternativeto/get-software.md) | After search_software or get_alternatives returned a url_name, or when the user pastes an alternativeto.net/software/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alternativeto%2Fget-software#inspect) |
| [`alternativeto/search-software`](../models/alternativeto/search-software.md) | Start here to resolve a product name to its url_name, then call get_software for details (structured license, pricing, rating, links) or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alternativeto%2Fsearch-software#inspect) |

## Quick start

[Preview `alternativeto/browse-software` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=alternativeto%2Fbrowse-software) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alternativeto/browse-software"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
