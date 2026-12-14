# Particle Advertising Sponsor API: pricing, parameters and code examples

`particle/advertising-sponsor` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to find who is buying advertising, or to go from a sponsor back to the company paying for it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |

## Details

One sponsor, returned directly: name, the company behind it, and its ad count, show reach and episode reach in the window.

### When to use

Use to find who is buying advertising, or to go from a sponsor back to the company paying for it. For where it runs use advertising/sponsor/shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": "<id>",
  "name": "<name>",
  "company": {},
  "ad_count": 0,
  "podcast_reach": 0,
  "episode_reach": 0,
  "first_seen_at": "<first_seen_at>",
  "last_seen_at": "<last_seen_at>"
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor.json`](../../../catalog/models/particle/advertising-sponsor.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor
