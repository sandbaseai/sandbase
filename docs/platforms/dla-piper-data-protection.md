# DLA Piper Data Protection API: 2 endpoints with pricing and code examples

Call 2 DLA Piper Data Protection endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dlapiperdataprotection/get-country-law`](../models/dlapiperdataprotection/get-country-law.md) | Reading a jurisdiction's data protection statutes, regulators, transfer rules, breach notification, or enforcement framework. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dlapiperdataprotection%2Fget-country-law#inspect) |
| [`dlapiperdataprotection/list-countries`](../models/dlapiperdataprotection/list-countries.md) | Discovering country slugs and URLs before reading country data protection laws with get_country_law. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dlapiperdataprotection%2Flist-countries#inspect) |

## Quick start

[Preview `dlapiperdataprotection/get-country-law` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dlapiperdataprotection%2Fget-country-law) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dlapiperdataprotection/get-country-law", "country": "united-states"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
