# Charity Commission API: 2 endpoints with pricing and code examples

Call 2 Charity Commission endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`charitycommission-gov-uk/get-charity`](../models/charitycommission-gov-uk/get-charity.md) | Retrieving a UK charity's legal name, activities summary, financial year ending, total income, total expenditure, and reporting status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=charitycommission-gov-uk%2Fget-charity#inspect) |
| [`charitycommission-gov-uk/search-charities`](../models/charitycommission-gov-uk/search-charities.md) | Searching UK registered charities in England and Wales by name or keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=charitycommission-gov-uk%2Fsearch-charities#inspect) |

## Quick start

[Preview `charitycommission-gov-uk/get-charity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=charitycommission-gov-uk%2Fget-charity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "charitycommission-gov-uk/get-charity", "charity_number": "220949"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
