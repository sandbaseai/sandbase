# Jmty API: 2 endpoints with pricing and code examples

Call 2 Jmty endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jmty-jp/listing`](../models/jmty-jp/listing.md) | After search, or for a pasted jmty.jp listing URL (…/article-{id}); not_found when the listing was removed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jmty-jp%2Flisting#inspect) |
| [`jmty-jp/search`](../models/jmty-jp/search.md) | Start here to find used items people sell or give away locally in Japan (bicycles, furniture, appliances); then call listing for photos,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jmty-jp%2Fsearch#inspect) |

## Quick start

[Preview `jmty-jp/listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jmty-jp%2Flisting) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jmty-jp/listing", "id": "1u7f6k"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
