# State Bar of California API: 4 endpoints with pricing and code examples

Call 4 State Bar of California endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`apps-calbar-ca/get-attorney`](../models/apps-calbar-ca/get-attorney.md) | Verify a specific California attorney's license status and discipline record once you have a bar_number from search_attorneys, a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-calbar-ca%2Fget-attorney#inspect) |
| [`apps-calbar-ca/list-search-options`](../models/apps-calbar-ca/list-search-options.md) | Before a structured search_attorneys call when you need a county, specialty, language or practice-area code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-calbar-ca%2Flist-search-options#inspect) |
| [`apps-calbar-ca/search-attorneys`](../models/apps-calbar-ca/search-attorneys.md) | Start here to find a bar_number for `get_attorney`, to verify that a named person holds a California law license, or to list certified… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-calbar-ca%2Fsearch-attorneys#inspect) |
| [`apps-calbar-ca/search-provisional-lawyers`](../models/apps-calbar-ca/search-provisional-lawyers.md) | Verify a provisionally licensed lawyer (license numbers look like PL-492436) or list the provisional lawyers a supervising attorney is… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apps-calbar-ca%2Fsearch-provisional-lawyers#inspect) |

## Quick start

[Preview `apps-calbar-ca/get-attorney` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=apps-calbar-ca%2Fget-attorney) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "apps-calbar-ca/get-attorney", "bar_number": "159601"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
