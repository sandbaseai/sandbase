# DOI Monthly Statistics API: pricing, parameters and code examples

`doi/monthly-statistics` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Chart DOI system growth or resolution volume over time.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/monthly-statistics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/monthly-statistics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/monthly-statistics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/monthly-statistics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/doi/monthly-statistics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Inclusive upper bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$.  |
| `from` | string |  | Inclusive lower bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$.  |

## Details

Monthly time series from handle `10.1000/1000`: resolutions per month (`DOI_RESOLUTIONS.monthlyResolutions`, since 1999) merged with registered DOI and prefix counts (`DOI_COUNTS`, since 2003), one row per month, windowed to `from..=to`.

### When to use

Chart DOI system growth or resolution volume over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/monthly-statistics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | Inclusive lower bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$. |
| `to` | string | No | Inclusive upper bound `YYYY-MM`. Pattern: ^[0-9]{4}-[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "from": "2025-01",
  "month_count": 12,
  "months": [
    {
      "doi_count": 391646425,
      "month": "2025-01",
      "prefix_count": 171339,
      "resolutions": 1747429801
    }
  ],
  "observed_at_ms": 1790282668578,
  "source_url": "https://doi.org/api/handles/10.1000/1000?type=DOI_RESOLUTIONS&type=DOI_COUNTS",
  "to": "2025-12"
}
```

### Notes

- Data comes from DOI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/monthly-statistics.json`](../../../catalog/models/doi/monthly-statistics.json) · Store page: https://www.sandbase.ai/model/doi/monthly-statistics
