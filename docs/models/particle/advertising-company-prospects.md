# Particle Advertising Company Prospects API: pricing, parameters and code examples

`particle/advertising-company-prospects` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use as a buy-side prospect list: where an advertiser could go next, with the shows it already buys as the reason.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-prospects", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-prospects', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-prospects", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-prospects", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-prospects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommendation, the company's own shows that led to it.  |
| `language` | string |  | Only shows in this ISO 639-1 language.  |
| `min_score` | number |  | Only recommendations at or above this score, within the 200 strongest.  |

## Details

Shows the company does not advertise on, ranked by relatedness to the shows it does, anchored on its main venues. Empty for a company with no podcast advertising.

### When to use

Use as a buy-side prospect list: where an advertiser could go next, with the shows it already buys as the reason.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-prospects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `include` | string | No | Pass via to attach, per recommendation, the company's own shows that led to it. |
| `min_score` | number | No | Only recommendations at or above this score, within the 200 strongest. |
| `language` | string | No | Only shows in this ISO 639-1 language. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "podcast": {},
      "score": 0,
      "band": "<band>",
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
Machine-readable: [`catalog/models/particle/advertising-company-prospects.json`](../../../catalog/models/particle/advertising-company-prospects.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-prospects
