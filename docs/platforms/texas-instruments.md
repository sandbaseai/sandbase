# Texas Instruments API: 4 endpoints with pricing and code examples

Call 4 Texas Instruments endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ti-com/datasheet`](../models/ti-com/datasheet.md) | Absolute maximum ratings, electrical characteristics, pin functions, recommended operating conditions or any other datasheet section of a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ti-com%2Fdatasheet#inspect) |
| [`ti-com/part-details`](../models/ti-com/part-details.md) | Price, stock availability, packaging or compliance data for one specific orderable part number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ti-com%2Fpart-details#inspect) |
| [`ti-com/product`](../models/ti-com/product.md) | Specs, lifecycle status, datasheet link, document list or pricing of a TI device when you know its part number or have a ti.com/product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ti-com%2Fproduct#inspect) |
| [`ti-com/search`](../models/ti-com/search.md) | Find TI parts for a function or spec ("buck converter 5V 3A", "I2C level shifter"), resolve a partial part number, or find app notes and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ti-com%2Fsearch#inspect) |

## Quick start

[Preview `ti-com/datasheet` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ti-com%2Fdatasheet) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ti-com/datasheet", "part_number": "LM358"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
