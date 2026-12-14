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

The Particle Advertising Timeseries API returns time-bucketed ad placement counts and aggregated totals for a given advertiser across podcast episodes, excluding internal network promos. Requests require either a sponsor ID or a company identifier, with optional filters for specific shows, publishers, date ranges, and bucket intervals. Aggregates include counts of total ads, host-read placements, pre-recorded ads, distinct podcasts, and distinct episodes.

### Use cases

- Track an advertiser's podcast ad volume week-over-week or month-over-month.
- Analyze the ratio of host-read versus pre-recorded ads run by a specific company over time.
- Measure an advertiser's placement cadence when restricted to a specific show or publisher.
- Evaluate historical reach by monitoring the count of distinct shows and episodes an advertiser bought across a date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-timeseries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "betterhelp", "published_after": "2024-01-01", "interval": "week"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buckets": [
    {
      "count": 20,
      "host_read_count": 16,
      "pre_recorded_count": 4,
      "start": "2024-01-01"
    }
  ],
  "distinct_episodes": 22951,
  "distinct_podcasts": 2666,
  "end": "2026-12-14",
  "host_read_count": 18400,
  "interval": "week",
  "pre_recorded_count": 8377,
  "start": "2024-01-01",
  "total_ads": 26777
}
```

### Response fields

| Field | Meaning |
|---|---|
| `buckets[]` | List of zero-filled, UTC-aligned time buckets covering the requested time range. |
| `buckets[].start` | Start date of the individual time interval formatted as YYYY-MM-DD. |
| `buckets[].count` | Total count of ad placements detected within this specific bucket. |
| `buckets[].host_read_count` | Count of host-read ad placements detected within this specific bucket. |
| `buckets[].pre_recorded_count` | Count of pre-recorded ad placements detected within this specific bucket. |
| `total_ads` | Total number of ad placements across the entire queried range. |
| `host_read_count` | Total number of host-read ad placements across the entire queried range. |
| `pre_recorded_count` | Total number of pre-recorded ad placements across the entire queried range. |
| `distinct_podcasts` | Count of unique podcasts containing placements for the target advertiser in the queried range. |
| `distinct_episodes` | Count of unique podcast episodes containing placements for the target advertiser in the queried range. |

### Notes

- Requests require exactly one of sponsor_id or company_id; company_id automatically aggregates all associated sponsors.
- Bucket intervals are UTC-aligned, with weekly intervals starting on Monday.
- If published_after is omitted, the range covers all available history; published_before defaults to the current time.
- To inspect specific placement records rather than aggregate time buckets, query [particle/advertising-company-placements](/apis/particle/advertising-company-placements).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-timeseries.json`](../../../catalog/models/particle/advertising-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/advertising-timeseries
