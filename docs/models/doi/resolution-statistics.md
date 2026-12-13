# DOI Resolution Statistics API: pricing, parameters and code examples

`doi/resolution-statistics` · data API · DOI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Size the DOI system or see where resolutions come from.

## Pricing

- **$0.01 per call** (USD)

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

DOI system resolution statistics published in handle `10.1000/1000` (`DOI_RESOLUTIONS` value, the home page's source): all-time and last-24-hour resolutions, rates per second, uptime, bot and content-negotiation shares, and resolutions per country in the last complete month.

### When to use

Size the DOI system or see where resolutions come from.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/doi/resolution-statistics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "all_time": 154862803930,
  "as_of": "2026-09-24T00:00:00Z",
  "bot_share": {
    "bot_count": 599149174,
    "bot_percent": 15.25,
    "month": "2026-08",
    "not_bot_count": 3330021755,
    "total": 3929170929
  },
  "by_country_last_month": [
    {
      "country_code": "US",
      "resolutions": 1558854291
    }
  ],
  "content_negotiation_share": {
    "conneg_percent": 3.83,
    "month": "2026-08",
    "not_conneg": 3778656822,
    "total": 3929170929
  },
  "country_count": 247,
  "last_24_hours": 122706457,
  "observed_at_ms": 1790282646586,
  "per_second_last_24_hours": 1420,
  "per_second_last_complete_month": 1466,
  "record_timestamp": "2026-09-24T07:48:27Z",
  "source_url": "https://doi.org/api/handles/10.1000/1000?type=DOI_RESOLUTIONS",
  "uptime_percentage": 100
}
```

### Notes

- Data comes from DOI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/doi/resolution-statistics.json`](../../../catalog/models/doi/resolution-statistics.json) · Store page: https://www.sandbase.ai/model/doi/resolution-statistics
