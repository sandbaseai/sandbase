# Particle Advertising Company Shows API: pricing, parameters and code examples

`particle/advertising-company-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for where a company advertises, ranked by volume, with the reads to sample.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Rows per page. This endpoint caps at 24.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only one show.  |
| `sponsor_id` | string |  | Narrow rows to this sponsor identity while keeping the company constraint.  |
| `publisher_id` | string |  | Only one publisher's shows.  |
| `preview_limit` | number |  | Previews per show when previews are included.  |
| `include_facets` | boolean |  | Include exhaustive show and network filter metadata; honoured only without a cursor.  |
| `include_previews` | string |  | Include recent ad segment previews per show.  |
| `include_sponsors` | string |  | Include company-wide sponsor totals.  |

## Details

Shows ranked by the company's ad count on them, each with its sponsor breakdown and recent preview segments. Beside data: company-wide sponsors and, when asked, facets.

### When to use

Use for where a company advertises, ranked by volume, with the reads to sample. Pages are at most 24 rows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `sponsor_id` | string | No | Narrow rows to this sponsor identity while keeping the company constraint. |
| `podcast_id` | string | No | Only one show. |
| `publisher_id` | string | No | Only one publisher's shows. |
| `include_facets` | boolean | No | Include exhaustive show and network filter metadata; honoured only without a cursor. |
| `include_sponsors` | string | No | Include company-wide sponsor totals. |
| `include_previews` | string | No | Include recent ad segment previews per show. |
| `preview_limit` | number | No | Previews per show when previews are included. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Rows per page. This endpoint caps at 24. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "podcast": {},
      "ad_count": 0,
      "episode_count": 0,
      "last_seen_at": "<last_seen_at>",
      "sponsors": [],
      "preview_segments": []
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-shows.json`](../../../catalog/models/particle/advertising-company-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-shows
