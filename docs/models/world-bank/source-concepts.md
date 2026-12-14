# World Bank Source Concepts API: pricing, parameters and code examples

`world-bank/source-concepts` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before `concept_values` or `source_data` on an unfamiliar source.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/source-concepts", "source_id": "6"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/source-concepts', {'source_id': '6'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/source-concepts", {
  "source_id": "6"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/source-concepts", sandbase.Params{
	"source_id": "6",
})
```

Same call via the path form: `POST /v1/api/world-bank/source-concepts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `source_id` | string | yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |

## Details

This API returns the structural dimension concepts available within a specified World Bank database source, such as Country, Series, or Time. It requires a single numeric database identifier passed as the `source_id` parameter. Call this endpoint to identify valid dimension keys prior to inspecting individual dimension values or fetching time series records.

### Use cases

- Inspecting supported query dimensions for an unfamiliar World Bank database source.
- Validating concept keys before querying allowed dimension members using [world-bank/concept-values](/apis/world-bank/concept-values).
- Checking whether a database includes specialized dimensions like Counterpart-Area alongside standard time and series keys.
- Building dynamic schema filters prior to retrieving raw database records through [world-bank/source-data](/apis/world-bank/source-data).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/source-concepts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"source_id": "6"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `source_id` | string | Yes | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "concepts": [
    {
      "id": "Country",
      "name": "Country"
    }
  ],
  "observed_at_ms": 1797196890541,
  "source_id": "6",
  "source_name": "International Debt Statistics",
  "source_url": "https://api.worldbank.org/v2/sources/6/concepts?format=json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `concepts` | List of structural dimension concepts available in the specified database source. |
| `concepts[].id` | Machine identifier for the concept, used as a key in subsequent concept value and metadata requests. |
| `concepts[].name` | Human-readable label for the dimension concept. |
| `observed_at_ms` | Timestamp in milliseconds since the Unix epoch recording when the response was captured. |
| `source_id` | Database source identifier matching the requested input string. |
| `source_name` | Full name of the World Bank database. |
| `source_url` | Upstream World Bank API endpoint URL used to retrieve the concept list. |

### Notes

- `source_id` must be formatted as a string containing 1 to 5 digits (for example, `"2"` for World Development Indicators or `"6"` for International Debt Statistics).
- The returned concept `id` strings can be passed directly to [world-bank/concept-values](/apis/world-bank/concept-values) to retrieve the allowed values for each dimension.
- This endpoint returns all dimensions defined for the requested database source in a single response array without pagination.
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/source-concepts.json`](../../../catalog/models/world-bank/source-concepts.json) · Store page: https://www.sandbase.ai/model/world-bank/source-concepts
