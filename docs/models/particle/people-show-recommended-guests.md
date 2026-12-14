# Particle People Show Recommended Guests API: pricing, parameters and code examples

`particle/people-show-recommended-guests` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use as a booking pipeline for a show: guests its peers chose that it has not had yet.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-show-recommended-guests", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-show-recommended-guests', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-show-recommended-guests", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-show-recommended-guests", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/people-show-recommended-guests` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommended guest, the related shows that booked them.  |

## Details

People who guested on the show's related shows but never on this one, ranked by venue relatedness and how many independent publishers chose them. Circuit regulars are excluded.

### When to use

Use as a booking pipeline for a show: guests its peers chose that it has not had yet.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-show-recommended-guests" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Pass via to attach, per recommended guest, the related shows that booked them. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "person": {},
      "score": 0,
      "band": "<band>",
      "shared_show_count": 0,
      "via": []
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-show-recommended-guests.json`](../../../catalog/models/particle/people-show-recommended-guests.json) · Store page: https://www.sandbase.ai/model/particle/people-show-recommended-guests
