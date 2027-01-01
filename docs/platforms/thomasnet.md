# Thomasnet API: 2 endpoints with pricing and code examples

Call 2 Thomasnet endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`thomasnet/company`](../models/thomasnet/company.md) | Search for industrial suppliers and manufacturers by company name on Thomasnet. Returns supplier profiles containing location details,… | [$0.002084–$0.04168 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=thomasnet%2Fcompany#inspect) |
| [`thomasnet/search`](../models/thomasnet/search.md) | Search North American industrial manufacturers, distributors, and service providers by keyword. Filter company profiles by geographic… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=thomasnet%2Fsearch#inspect) |

## Quick start

[Preview `thomasnet/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=thomasnet%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thomasnet/company", "company": "Parker Hannifin"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
