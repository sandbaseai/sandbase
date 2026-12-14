# DOI Resolution Statistics API: pricing, parameters and code examples

`doi/resolution-statistics` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Size the DOI system or see where resolutions come from.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doi/resolution-statistics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('doi/resolution-statistics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("doi/resolution-statistics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "doi/resolution-statistics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/doi/resolution-statistics` with the body above minus `model`.

## Details

This endpoint returns aggregate usage, availability, and performance metrics for the global DOI resolution infrastructure. It provides all-time and recent resolution counts, processing throughput, bot activity proportions, and a geographic breakdown for the last complete month. The request requires no parameters.

### Use cases

- Assess the overall scale and recent throughput of the DOI resolution system.
- Evaluate the volume of resolution traffic originating from specific countries.
- Measure the proportion of automated crawler activity versus human traffic across DOI links.
- Monitor service reliability and performance via reported uptime and rates per second.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/resolution-statistics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "all_time": 168592077242,
  "as_of": "2026-12-11T00:00:00Z",
  "bot_share": {
    "bot_count": 799534334,
    "bot_percent": 13.45,
    "month": "2026-11",
    "not_bot_count": 5145081545,
    "total": 5944615879
  },
  "by_country_last_month": [
    {
      "country_code": "US",
      "resolutions": 2355965367
    }
  ],
  "content_negotiation_share": {
    "conneg_percent": 2.01,
    "month": "2026-11",
    "not_conneg": 5825417233,
    "total": 5944615879
  },
  "country_count": 243,
  "last_24_hours": 182221866,
  "observed_at_ms": 1797150539452,
  "per_second_last_24_hours": 2109,
  "per_second_last_complete_month": 2293,
  "record_timestamp": "2026-12-11T10:16:30Z",
  "source_url": "https://doi.org/api/handles/10.1000/1000?type=DOI_RESOLUTIONS",
  "uptime_percentage": 99.97
}
```

### Response fields

| Field | Meaning |
|---|---|
| `all_time` | Total cumulative number of DOI resolutions recorded across the history of the DOI system. |
| `last_24_hours` | Total number of resolutions processed during the preceding 24-hour window. |
| `per_second_last_24_hours` | Average resolution throughput in requests per second over the last 24 hours. |
| `uptime_percentage` | System availability rate expressed as a percentage. |
| `bot_share.bot_percent` | Percentage of total resolutions attributed to automated bots and crawlers during the specified month. |
| `content_negotiation_share.conneg_percent` | Percentage of resolutions that used HTTP content negotiation during the specified month. |
| `by_country_last_month[].country_code` | Two-letter ISO country code identifying the resolution origin. |
| `by_country_last_month[].resolutions` | Total count of successful resolutions initiated from the specified country during the last complete month. |
| `as_of` | ISO 8601 timestamp indicating the date and time when the statistics snapshot was compiled. |

### Notes

- This endpoint takes no request parameters or body.
- Metrics categorized by month (such as bot share, content negotiation, and country counts) represent the previous complete calendar month rather than real-time data.
- For historical multi-month trends, refer to [doi/monthly-statistics](/apis/doi/monthly-statistics).
- Data comes from DOI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/resolution-statistics.json`](../../../catalog/models/doi/resolution-statistics.json) · Store page: https://www.sandbase.ai/model/doi/resolution-statistics
