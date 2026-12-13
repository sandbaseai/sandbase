# Particle Advertising Timeseries API: pricing, parameters and code examples

`particle/advertising-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use for how an advertiser's podcast spend trends by week or month, optionally on one show or network, and its host-read mix.

## Pricing

- **$0.05 per call** (USD)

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

The Particle Advertising Timeseries API returns time-bucketed placement volumes and cumulative placement totals for a podcast sponsor or company. It requires either a sponsor identifier or a company identifier to aggregate ad metrics across specified UTC intervals. You can optionally filter placements by individual show, publisher, or publication date range.

### Use cases

- Track weekly or monthly podcast advertising volume trends for a specific sponsor.
- Measure the ratio of host-read versus pre-recorded ad placements across an advertiser's campaigns.
- Monitor an advertiser's placement cadence within a specific podcast or publisher network.
- Identify seasonal changes in podcast sponsorship frequency using custom date ranges.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a2c0ea45d441303afb3441d1f8fc82cb2fdac950917be6cec1a5be2691fb17ad",
      "capability": "advertising/timeseries",
      "error": {
        "code": "missing_option",
        "message": "advertising/timeseries requires one of sponsor_id or company_id.",
        "status": 400
      },
      "feedbackRef": "azcXDKjlNy6",
      "feedbackToken": "v1.WyJhMmMwZWE0NWQ0NDEzMDNhZmIzNDQxZDFmOGZjODJjYjJmZGFjOTUwOTE3YmU2Y2VjMWE1YmUyNjkxZmIxN2FkIiwicGFydGljbGUiLCJhZHZlcnRpc2luZy90aW1lc2VyaWVzIiwxNzk3MTgwOTQzXQ...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier assigned to the query. |
| `alexandria[].capability` | The capability name handling the query, returned as advertising/timeseries. |
| `alexandria[].error.code` | Machine-readable error classification string, such as missing_option. |
| `alexandria[].error.message` | Human-readable explanation of why the request could not be processed. |
| `alexandria[].error.status` | Standard HTTP status code corresponding to the error condition. |
| `alexandria[].feedbackRef` | Reference key used when tracing requests or logging feedback. |
| `alexandria[].provider` | Upstream service provider that generated the response, returned as particle. |

### Notes

- Requests require exactly one of `sponsor_id` or `company_id`; omitting both results in a 400 validation error.
- Buckets are zero-filled and UTC-aligned; weekly buckets begin on Monday.
- Network promotional placements are excluded from placement counts and totals.
- To obtain identifiers for query filtering, reference [particle/advertising-sponsor](/apis/particle/advertising-sponsor) or [particle/advertising-company](/apis/particle/advertising-company).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-timeseries.json`](../../../catalog/models/particle/advertising-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/advertising-timeseries
