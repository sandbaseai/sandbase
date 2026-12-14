# Particle Bias Publisher Shows API: pricing, parameters and code examples

`particle/bias-publisher-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to list a network's shows by political lean, or only the ones in a bucket.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publisher-shows", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publisher-shows', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publisher-shows", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publisher-shows", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publisher-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |
| `bias` | string |  | Only these buckets, comma-separated to match any, for example LEFT,LEANS_LEFT.  |
| `sort` | string |  | lean_score on the -3 to +3 scale, evaluated_at by recency, or name.  |
| `limit` | number |  | Maximum records to return.  |
| `order` | string |  | Sort direction.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `political_context` | string |  | Restrict the corpus to one political framework before aggregating.  |
| `include_non_political` | string |  | Include shows rated NOT_POLITICAL. Set false for political shows only.  |

## Details

The publisher's analysed shows with their latest bias analysis attached.

### When to use

Use to list a network's shows by political lean, or only the ones in a bucket.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publisher-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |
| `bias` | string | No | Only these buckets, comma-separated to match any, for example LEFT,LEANS_LEFT. |
| `political_context` | string | No | Restrict the corpus to one political framework before aggregating. |
| `include_non_political` | string | No | Include shows rated NOT_POLITICAL. Set false for political shows only. |
| `sort` | string | No | lean_score on the -3 to +3 scale, evaluated_at by recency, or name. |
| `order` | string | No | Sort direction. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "podcast": {},
      "bias": {}
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publisher-shows.json`](../../../catalog/models/particle/bias-publisher-shows.json) · Store page: https://www.sandbase.ai/model/particle/bias-publisher-shows
