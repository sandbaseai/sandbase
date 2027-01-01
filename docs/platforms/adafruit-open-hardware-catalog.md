# Adafruit Open Hardware Catalog API: 4 endpoints with pricing and code examples

Call 4 Adafruit Open Hardware Catalog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`adafruit/get-category`](../models/adafruit/get-category.md) | Browsing products and subcategories within an Adafruit hardware category such as Arduino (17), Sensors (35), or Feather (943). | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=adafruit%2Fget-category#inspect) |
| [`adafruit/get-product`](../models/adafruit/get-product.md) | Inspecting full technical specs, stock availability, manufacturer part number, or volume discount pricing for a known Adafruit product. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=adafruit%2Fget-product#inspect) |
| [`adafruit/search-guides`](../models/adafruit/search-guides.md) | Finding wiring guides, CircuitPython/Arduino tutorials, and pinout documentation on learn.adafruit.com. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=adafruit%2Fsearch-guides#inspect) |
| [`adafruit/search-products`](../models/adafruit/search-products.md) | Finding microcontrollers, sensors, breakout boards, Feather/QT Py boards, or maker electronics on adafruit.com. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=adafruit%2Fsearch-products#inspect) |

## Quick start

[Preview `adafruit/get-category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=adafruit%2Fget-category) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adafruit/get-category", "category_id": "17"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
