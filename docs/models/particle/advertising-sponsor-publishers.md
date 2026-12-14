# Particle Advertising Sponsor Publishers API: pricing, parameters and code examples

`particle/advertising-sponsor-publishers` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to tell network buys from per-show buys: a sponsor at 60 to 100 percent coverage of several publishers is buying bundles.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-publishers", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-publishers', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-publishers", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-publishers", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-publishers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

Publishers the sponsor advertises across, ordered by how many of each catalogue's shows it appears on. High coverage across a network is the signature of a network buy.

### When to use

Use to tell network buys from per-show buys: a sponsor at 60 to 100 percent coverage of several publishers is buying bundles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-publishers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "publisher": {},
      "podcast_coverage": 0,
      "publisher_podcast_count": 0,
      "coverage_share": 0,
      "ad_count": 0,
      "episode_reach": 0,
      "first_seen_at": "<first_seen_at>",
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
Machine-readable: [`catalog/models/particle/advertising-sponsor-publishers.json`](../../../catalog/models/particle/advertising-sponsor-publishers.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-publishers
