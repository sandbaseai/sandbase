# Unity API: 4 endpoints with pricing and code examples

Call 4 Unity endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`unity/get-doc-index`](../models/unity/get-doc-index.md) | Listing Markdown documentation guides and URLs within a specific Unity documentation product. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=unity%2Fget-doc-index#inspect) |
| [`unity/get-package`](../models/unity/get-package.md) | Inspecting a Unity UPM package's latest version, compatible Unity version, dependencies, keywords, and documentation URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=unity%2Fget-package#inspect) |
| [`unity/list-doc-products`](../models/unity/list-doc-products.md) | List Unity documentation products, descriptions, and LLM index URLs. Filter documentation catalog entries by search query and set record… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=unity%2Flist-doc-products#inspect) |
| [`unity/list-releases`](../models/unity/list-releases.md) | Checking the latest Unity 6 / LTS / Beta Editor versions, release dates, release notes URLs, and supported platforms. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=unity%2Flist-releases#inspect) |

## Quick start

[Preview `unity/get-doc-index` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=unity%2Fget-doc-index) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "unity/get-doc-index", "product": "ai"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
