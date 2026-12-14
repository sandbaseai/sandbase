# Particle Rankings Sources API: pricing, parameters and code examples

`particle/rankings-sources` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to check which chart sources exist and how fresh the snapshot is.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/rankings-sources"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/rankings-sources', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/rankings-sources", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/rankings-sources", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/rankings-sources` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns the list of available chart sources and chart types alongside their current row counts and snapshot timestamps. It requires no mandatory parameters, though it accepts optional pagination parameters to limit results or retrieve subsequent pages.

### Use cases

- Verify which podcast chart providers and chart types are currently available in the dataset.
- Check the freshness of the latest chart data by inspecting the capture timestamp.
- Monitor total entry counts per chart source to estimate ingestion or processing workloads.
- Validate source and chart type parameters before querying specific ranking endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/rankings-sources" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "chart_type": "top_podcasts",
      "current_row_count": 1652565,
      "latest_captured_at": "2026-12-13T14:42:21.155317Z",
      "source": "apple"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | List of available ranking source configurations and their snapshot metrics. |
| `data[].chart_type` | The category or structure of the ranking chart, such as top_podcasts. |
| `data[].current_row_count` | The total number of ranking records present in the latest snapshot for this source and chart type. |
| `data[].latest_captured_at` | The ISO 8601 UTC timestamp indicating when the live snapshot was most recently captured. |
| `data[].source` | The platform or provider originating the ranking data, such as apple or spotify. |
| `has_more` | Boolean flag indicating whether more pages of results remain. |

### Notes

- Pagination is handled via the optional limit and cursor parameters; omit both to receive the initial set of records.
- Timestamps are formatted as ISO 8601 strings in UTC.
- Values found in source and chart_type can be passed as filter parameters into endpoints such as [particle/rankings-charts](/apis/particle/rankings-charts) and [particle/rankings-history](/apis/particle/rankings-history).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/rankings-sources.json`](../../../catalog/models/particle/rankings-sources.json) · Store page: https://www.sandbase.ai/model/particle/rankings-sources
