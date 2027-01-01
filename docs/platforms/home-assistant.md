# Home Assistant API: 3 endpoints with pricing and code examples

Call 3 Home Assistant endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`home-assistant/get-integration`](../models/home-assistant/get-integration.md) | Look up a Home Assistant integration by domain slug to retrieve metadata, IoT class, quality scale rating, and official documentation links. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=home-assistant%2Fget-integration#inspect) |
| [`home-assistant/get-registry-summary`](../models/home-assistant/get-registry-summary.md) | When you want aggregate statistics across all Home Assistant integrations. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=home-assistant%2Fget-registry-summary#inspect) |
| [`home-assistant/search-integrations`](../models/home-assistant/search-integrations.md) | Search the Home Assistant registry for integration records and count totals filtered by keyword query, integration type, IoT class, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=home-assistant%2Fsearch-integrations#inspect) |

## Quick start

[Preview `home-assistant/get-integration` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=home-assistant%2Fget-integration) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "home-assistant/get-integration", "domain": "mqtt"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
