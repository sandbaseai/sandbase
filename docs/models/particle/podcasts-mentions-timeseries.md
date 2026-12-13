# Particle Podcasts Mentions Timeseries API: pricing, parameters and code examples

`particle/podcasts-mentions-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Use for how mentions of a person or company trend by day, week or month, optionally within one show or network.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-mentions-timeseries"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-mentions-timeseries', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-mentions-timeseries", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-mentions-timeseries", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-mentions-timeseries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `role` | string |  | Constrain how the entity participates.  |
| `interval` | string |  | Bucket width. Weeks start on Monday; all buckets are UTC-aligned.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `entity_id` | string |  | Entity slug or id.  |
| `company_id` | string |  | Company slug, domain or id.  |
| `podcast_id` | string |  | Only mentions inside one show.  |
| `include_ads` | boolean |  | Count mentions inside ad reads too.  |
| `publisher_id` | string |  | Only mentions on one publisher's shows.  |
| `published_after` | string |  | Only episodes published on or after this date. Omit for all time.  |
| `published_before` | string |  | Only episodes published on or before this date. Defaults to now.  |

## Details

This endpoint returns zero-filled UTC timeseries buckets and aggregated totals for podcast mentions of an entity or company. Requests require either an entity_id or a company_id to generate the timeline. Results can be grouped by custom intervals and filtered by show, publisher, language, participant role, and publication date.

### Use cases

- Track weekly trends in podcast mentions for a specific company or brand.
- Measure the volume of appearances for an individual entity acting specifically as a guest.
- Evaluate how frequently a topic or entity is discussed across a single publisher's network.
- Analyze historical mention frequency over time without paging through individual episode mentions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-mentions-timeseries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | No | Entity slug or id. |
| `company_id` | string | No | Company slug, domain or id. |
| `podcast_id` | string | No | Only mentions inside one show. |
| `publisher_id` | string | No | Only mentions on one publisher's shows. |
| `role` | string | No | Constrain how the entity participates. |
| `include_ads` | boolean | No | Count mentions inside ad reads too. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `published_after` | string | No | Only episodes published on or after this date. Omit for all time. |
| `published_before` | string | No | Only episodes published on or before this date. Defaults to now. |
| `interval` | string | No | Bucket width. Weeks start on Monday; all buckets are UTC-aligned. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "980fb0d11ff983dce8d9b84f50582d94f885604c80a49d53858dfe4f3a2aeb5d",
      "capability": "podcasts/mentions/timeseries",
      "error": {
        "code": "missing_option",
        "message": "podcasts/mentions/timeseries requires one of entity_id or company_id.",
        "status": 400
      },
      "feedbackRef": "aY0eeqay4Px",
      "feedbackToken": "v1.WyI5ODBmYjBkMTFmZjk4M2RjZThkOWI4NGY1MDU4MmQ5NGY4ODU2MDRjODBhNDlkNTM4NThkZmU0ZjNhMmFlYjVkIiwicGFydGljbGUiLCJwb2RjYXN0cy9tZW50aW9ucy90aW1lc2VyaWVzIiwxNzk3MT...",
      "provider": "particle"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution metadata, results, or error diagnostics for the requested timeseries operation. |
| `alexandria[].alexandriaId` | The unique hex-encoded identifier assigned to this API execution request. |
| `alexandria[].capability` | The specific capability name invoked for the query, such as podcasts/mentions/timeseries. |
| `alexandria[].error` | An object describing validation failures or request processing errors. |
| `alexandria[].error.code` | A machine-readable string identifying the error type, such as missing_option. |
| `alexandria[].error.message` | A human-readable explanation specifying why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 400. |
| `alexandria[].feedbackRef` | An alphanumeric reference identifier used to track or submit feedback about the query. |
| `alexandria[].feedbackToken` | A signed base64-encoded token tied to this request execution. |
| `alexandria[].provider` | The internal provider service handling the request, such as particle. |

### Notes

- Requests require at least one identifier parameter: entity_id or company_id.
- Returned timeseries ranges are capped at 1,000 buckets, with weekly buckets aligned to UTC Mondays.
- For granular mention details instead of aggregated time buckets, query [particle/podcasts-mentions](/apis/particle/podcasts-mentions) or [particle/podcasts-show-mentions](/apis/particle/podcasts-show-mentions).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-mentions-timeseries.json`](../../../catalog/models/particle/podcasts-mentions-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-mentions-timeseries
