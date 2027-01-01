# DigiKey US API: 2 endpoints with pricing and code examples

Call 2 DigiKey US endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`digikey/product`](../models/digikey/product.md) | You have a manufacturer part number, a DigiKey part number or a DigiKey product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=digikey%2Fproduct#inspect) |
| [`digikey/search`](../models/digikey/search.md) | You have a product name or part of a part number, such as raspberry pi pico. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=digikey%2Fsearch#inspect) |

## Quick start

[Preview `digikey/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=digikey%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "digikey/product", "part_number": "ESP32-DEVKITC-32E"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
