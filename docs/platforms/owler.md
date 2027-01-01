# Owler API: 1 endpoints with pricing and code examples

Call 1 Owler endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`owler/company`](../models/owler/company.md) | Retrieve firmographic data, executive leadership, financial metrics, and competitor information using an Owler company profile URL. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=owler%2Fcompany#inspect) |

## Quick start

[Preview `owler/company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=owler%2Fcompany) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "owler/company", "url": "https://www.owler.com/company/stripe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
