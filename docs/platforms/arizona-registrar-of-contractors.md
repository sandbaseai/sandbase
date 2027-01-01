# Arizona Registrar of Contractors API: 4 endpoints with pricing and code examples

Call 4 Arizona Registrar of Contractors endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`azroc-my-site/get-classification-description`](../models/azroc-my-site/get-classification-description.md) | After search_contractors or get_license, to explain what work a license's classification permits. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azroc-my-site%2Fget-classification-description#inspect) |
| [`azroc-my-site/get-license`](../models/azroc-my-site/get-license.md) | After search_contractors, with a license's license_id, to verify status, bonding and complaint history. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azroc-my-site%2Fget-license#inspect) |
| [`azroc-my-site/list-classifications`](../models/azroc-my-site/list-classifications.md) | To pick the exact classification spelling before a filtered search_contractors call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azroc-my-site%2Flist-classifications#inspect) |
| [`azroc-my-site/search-contractors`](../models/azroc-my-site/search-contractors.md) | Start here to find a contractor and the `license_id` of each of its licenses; then call get_license for the full record, bonds and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azroc-my-site%2Fsearch-contractors#inspect) |

## Quick start

[Preview `azroc-my-site/get-classification-description` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=azroc-my-site%2Fget-classification-description) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "azroc-my-site/get-classification-description", "license_id": "a0ot0000000NcO3AAK"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
