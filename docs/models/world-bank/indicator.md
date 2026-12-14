# World Bank Indicator API: pricing, parameters and code examples

`world-bank/indicator` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an indicator id and need its definition or its source before calling `data`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/indicator", "indicator_id": "NY.GDP.MKTP.CD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/indicator', {'indicator_id': 'NY.GDP.MKTP.CD'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/indicator", {
  "indicator_id": "NY.GDP.MKTP.CD"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/indicator", sandbase.Params{
	"indicator_id": "NY.GDP.MKTP.CD",
})
```

Same call via the path form: `POST /v1/api/world-bank/indicator` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `source_id` | string |  | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |
| `indicator_id` | string | yes | Indicator code, e.g. NY.GDP.MKTP.CD. Pattern: ^[A-Za-z0-9._-]+$.  |

## Details

One indicator's metadata: name, unit, source, source note (definition), source organization and topics. Pass `source_id` when the code exists in several databases (SP.POP.TOTL is in 2 and 40).

### When to use

You have an indicator id and need its definition or its source before calling `data`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/indicator" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"indicator_id": "NY.GDP.MKTP.CD"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `indicator_id` | string | Yes | Indicator code, e.g. NY.GDP.MKTP.CD. Pattern: ^[A-Za-z0-9._-]+$. |
| `source_id` | string | No | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "indicator": {
    "indicator_id": "NY.GDP.MKTP.CD",
    "name": "GDP (current US$)",
    "source_id": "2",
    "source_name": "World Development Indicators",
    "source_note": "Gross domestic product is the total income earned through the production of goods and services in an economic territory during an accounting period. It can b...",
    "source_organization": "Country official statistics, National Statistical Organizations and/or Central Banks;\nNational Accounts data files, Organisation for Economic Co-operation an...",
    "source_url": "https://data.worldbank.org/indicator/NY.GDP.MKTP.CD",
    "topics": [
      {
        "name": "Economy & Growth",
        "topic_id": "3"
      }
    ],
    "unit": null
  },
  "observed_at_ms": 1797196889145,
  "source_url": "https://api.worldbank.org/v2/indicator/NY.GDP.MKTP.CD?format=json"
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/indicator.json`](../../../catalog/models/world-bank/indicator.json) · Store page: https://www.sandbase.ai/model/world-bank/indicator
