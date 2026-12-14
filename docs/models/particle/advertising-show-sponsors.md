# Particle Advertising Show Sponsors API: pricing, parameters and code examples

`particle/advertising-show-sponsors` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for every advertiser on one show with counts and recency, or one company's brands on it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-show-sponsors", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-show-sponsors', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-show-sponsors", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-show-sponsors", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-show-sponsors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `company_id` | string |  | Only sponsors linked to this company: a multi-brand advertiser's footprint on one show.  |

## Details

Per-sponsor activity on the show, most ads first. Network promos are excluded.

### When to use

Use for every advertiser on one show with counts and recency, or one company's brands on it. Set since and until on shows with extensive ad history to keep the query bounded.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-show-sponsors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `company_id` | string | No | Only sponsors linked to this company: a multi-brand advertiser's footprint on one show. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "sponsor": {},
      "ad_count": 0,
      "episode_count": 0,
      "last_seen_at": "<last_seen_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-show-sponsors.json`](../../../catalog/models/particle/advertising-show-sponsors.json) · Store page: https://www.sandbase.ai/model/particle/advertising-show-sponsors
