# Apple Developer Documentation API: 4 endpoints with pricing and code examples

Call 4 Apple Developer Documentation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`developer-apple/get-documentation`](../models/developer-apple/get-documentation.md) | Read the API contract of a framework or symbol, the requirements of an entitlement key, or the text of a documentation article, given its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-apple%2Fget-documentation#inspect) |
| [`developer-apple/list-symbols`](../models/developer-apple/list-symbols.md) | Enumerate the API surface of a framework (all types, methods and properties with their paths), or list every entitlement key under… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-apple%2Flist-symbols#inspect) |
| [`developer-apple/list-technologies`](../models/developer-apple/list-technologies.md) | List Apple frameworks, developer tools, and module paths with abstracts and supported languages using group, query, limit, and cursor… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-apple%2Flist-technologies#inspect) |
| [`developer-apple/search`](../models/developer-apple/search.md) | Find the documentation path of a framework, symbol, entitlement or article by name or topic before calling `get_documentation`, or find… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=developer-apple%2Fsearch#inspect) |

## Quick start

[Preview `developer-apple/get-documentation` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=developer-apple%2Fget-documentation) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "developer-apple/get-documentation", "path": "familycontrols/familyactivitypicker"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
