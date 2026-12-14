# Particle Advertising Timeseries API: pricing, parameters and code examples

`particle/advertising-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how an advertiser's podcast spend trends by week or month, optionally on one show or network, and its host-read mix.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-timeseries"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-timeseries', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-timeseries", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-timeseries", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/advertising-timeseries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `interval` | string |  | Bucket width. Weeks start on Monday; all buckets are UTC-aligned.  |
| `company_id` | string |  | Company id, domain or entity slug; aggregates every sponsor linked to it.  |
| `podcast_id` | string |  | Only placements on one show.  |
| `sponsor_id` | string |  | Sponsor id. Exactly one of sponsor_id or company_id.  |
| `publisher_id` | string |  | Only placements on one publisher's shows.  |
| `published_after` | string |  | Inclusive start of the range. Omit for all time.  |
| `published_before` | string |  | End of the range; a bare date covers the whole day. Defaults to now.  |

## Details

Zero-filled UTC buckets under buckets, with range totals beside them at the top level. Totals: total_ads, host_read_count, pre_recorded_count, distinct_podcasts, distinct_episodes. Network promos are excluded.

### When to use

Use for how an advertiser's podcast spend trends by week or month, optionally on one show or network, and its host-read mix.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-timeseries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sponsor_id` | string | No | Sponsor id. Exactly one of sponsor_id or company_id. |
| `company_id` | string | No | Company id, domain or entity slug; aggregates every sponsor linked to it. |
| `podcast_id` | string | No | Only placements on one show. |
| `publisher_id` | string | No | Only placements on one publisher's shows. |
| `published_after` | string | No | Inclusive start of the range. Omit for all time. |
| `published_before` | string | No | End of the range; a bare date covers the whole day. Defaults to now. |
| `interval` | string | No | Bucket width. Weeks start on Monday; all buckets are UTC-aligned. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buckets": [
    {
      "start": "<start>",
      "count": 0,
      "host_read_count": 0,
      "pre_recorded_count": 0
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-timeseries.json`](../../../catalog/models/particle/advertising-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/advertising-timeseries
