# pub.dev API: 3 endpoints with pricing and code examples

Call 3 pub.dev endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pub/get-package`](../models/pub/get-package.md) | Inspecting a specific pub.dev package by name or package URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=pub%2Fget-package#inspect) |
| [`pub/get-package-versions`](../models/pub/get-package-versions.md) | Checking recent releases, archive hashes, or SDK compatibility across versions of a pub.dev package. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=pub%2Fget-package-versions#inspect) |
| [`pub/search-packages`](../models/pub/search-packages.md) | Finding Dart or Flutter packages by keyword, topic, or sort order before fetching details with get_package. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=pub%2Fsearch-packages#inspect) |

## Quick start

[Preview `pub/get-package` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pub%2Fget-package) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pub/get-package", "name": "http"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
