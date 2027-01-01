# NHTSA vPIC API: 9 endpoints with pricing and code examples

Call 9 NHTSA vPIC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vpic-nhtsa-dot/decode-vin`](../models/vpic-nhtsa-dot/decode-vin.md) | Dealer inventory intake, title or listing checks: turn a 17-character VIN into structured vehicle identity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Fdecode-vin#inspect) |
| [`vpic-nhtsa-dot/decode-vin-batch`](../models/vpic-nhtsa-dot/decode-vin-batch.md) | Bulk inventory or fleet intake. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Fdecode-vin-batch#inspect) |
| [`vpic-nhtsa-dot/decode-wmi`](../models/vpic-nhtsa-dot/decode-wmi.md) | Identify who built a vehicle from a VIN prefix without a full VIN, or check whether a WMI is registered with NHTSA. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Fdecode-wmi#inspect) |
| [`vpic-nhtsa-dot/get-manufacturer`](../models/vpic-nhtsa-dot/get-manufacturer.md) | After decode_vin (manufacturer_id) or list_manufacturers, to see who a registrant is and where they are; or to search the registry by name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Fget-manufacturer#inspect) |
| [`vpic-nhtsa-dot/list-makes`](../models/vpic-nhtsa-dot/list-makes.md) | Discovery before list_models: find the make ID or exact make name vPIC uses. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Flist-makes#inspect) |
| [`vpic-nhtsa-dot/list-manufacturers`](../models/vpic-nhtsa-dot/list-manufacturers.md) | Enumerate the registry page by page; use get_manufacturer to search by name instead. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Flist-manufacturers#inspect) |
| [`vpic-nhtsa-dot/list-models`](../models/vpic-nhtsa-dot/list-models.md) | Enumerate what a make sold in a model year (1981+), or resolve a model ID. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Flist-models#inspect) |
| [`vpic-nhtsa-dot/list-variables`](../models/vpic-nhtsa-dot/list-variables.md) | Interpret decode_vin attributes and error codes, or enumerate the allowed values of a lookup variable. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Flist-variables#inspect) |
| [`vpic-nhtsa-dot/list-wmis`](../models/vpic-nhtsa-dot/list-wmis.md) | Map a manufacturer to the VIN prefixes it uses, or check which vehicle types a WMI covers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vpic-nhtsa-dot%2Flist-wmis#inspect) |

## Quick start

[Preview `vpic-nhtsa-dot/decode-vin` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vpic-nhtsa-dot%2Fdecode-vin) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vpic-nhtsa-dot/decode-vin", "vin": "1HGCM82633A004352"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
