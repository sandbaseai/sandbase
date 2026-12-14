# Particle Podcasts Mentions Timeseries API: pricing, parameters and code examples

`particle/podcasts-mentions-timeseries` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for how mentions of a person or company trend by day, week or month, optionally within one show or network.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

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

Zero-filled UTC buckets under buckets, with range totals beside them at the top level. Totals: total_episodes, total_mentions, distinct_podcasts, and the resolved entity or company block. Ranges are capped at 1000 buckets.

### When to use

Use for how mentions of a person or company trend by day, week or month, optionally within one show or network. One call instead of paging podcasts/mentions per period.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buckets": [
    {
      "start": "<start>",
      "episode_count": 0,
      "mention_count": 0
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-mentions-timeseries.json`](../../../catalog/models/particle/podcasts-mentions-timeseries.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-mentions-timeseries
