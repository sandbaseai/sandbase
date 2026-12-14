# World Bank Sources API: pricing, parameters and code examples

`world-bank/sources` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find the source id of a database (2 WDI, 6 IDS, 15 GEM) or to read its vintage.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/sources"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/sources', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/sources", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/sources", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/world-bank/sources` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `source_id` | string |  | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections.…  |

## Details

List the databases (sources) the World Bank Indicators API posts, with code, vintage (`last_updated`) and whether data and metadata are available, or look one up by `source_id`. Source ids scope `indicators`, `data`, `source_data`, `source_concepts`, `concept_values` and `metadata`.

### When to use

Start here to find the source id of a database (2 WDI, 6 IDS, 15 GEM) or to read its vintage.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/sources" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `source_id` | string | No | World Bank database (source) id as a string, exactly as the API returns it: 2 = World Development Indicators, 6 = International Debt Statistics, 15 = Global Economic Monitor, 40 = Population estimates and projections. Pattern: ^[0-9]{1,5}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": null,
  "observed_at_ms": 1789999322168,
  "page": 1,
  "pages": 1,
  "per_page": 50,
  "records": [
    {
      "code": "WDI",
      "concepts": 3,
      "data_availability": true,
      "description": null,
      "last_updated": "2026-07-13",
      "metadata_availability": true,
      "name": "World Development Indicators",
      "source_id": "2",
      "url": null
    }
  ],
  "source_url": "https://api.worldbank.org/v2/sources/2?format=json",
  "total": 1,
  "warnings": []
}
```

### Notes

- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/sources.json`](../../../catalog/models/world-bank/sources.json) · Store page: https://www.sandbase.ai/model/world-bank/sources
