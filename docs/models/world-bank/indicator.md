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

Returns comprehensive metadata for a specific World Bank indicator code, including its title, official definition, measurement unit, topics, and source organization. It requires a valid indicator code and optionally accepts a source database ID to resolve indicators present across multiple databases.

### Use cases

- Look up the methodology and definition of an indicator before querying time-series data.
- Verify the measurement unit and reporting agency associated with a specific metric.
- Disambiguate indicators that share codes across different databases like World Development Indicators and Population projections.
- Categorize indicators into macroeconomic or development topics for display in user interfaces.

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

### Response fields

| Field | Meaning |
|---|---|
| `indicator.indicator_id` | The unique indicator code requested, such as NY.GDP.MKTP.CD. |
| `indicator.name` | The full descriptive name of the indicator. |
| `indicator.source_id` | The numeric ID of the source database as a string, such as 2 for World Development Indicators. |
| `indicator.source_name` | The plain text name of the source database. |
| `indicator.source_note` | The detailed textual definition and methodological note for the indicator. |
| `indicator.source_organization` | The reporting organizations or statistical agencies providing the underlying data. |
| `indicator.topics[].name` | The name of the broad subject category assigned to the indicator. |
| `indicator.topics[].topic_id` | The numeric identifier for the topic category as a string. |
| `indicator.unit` | The specific unit of measurement, or null if unassigned or embedded in the indicator name. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the metadata record was retrieved. |

### Notes

- The indicator_id must match the pattern ^[A-Za-z0-9._-]+$, such as NY.GDP.MKTP.CD.
- When an indicator exists in multiple databases (e.g., SP.POP.TOTL), provide source_id matching ^[0-9]{1,5}$ to retrieve the correct database metadata.
- Once the metadata is confirmed, fetch the actual metric values using the [world-bank/data](/apis/world-bank/data) endpoint.
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/indicator.json`](../../../catalog/models/world-bank/indicator.json) · Store page: https://www.sandbase.ai/model/world-bank/indicator
