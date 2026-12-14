# Particle Suitability Publisher API: pricing, parameters and code examples

`particle/suitability-publisher` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for how brand-safe a network's catalogue is as a whole and where its exposure sits.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/suitability-publisher", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/suitability-publisher', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/suitability-publisher", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/suitability-publisher", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/suitability-publisher` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher.  |

## Details

Suitability rolled up across a publisher's analysed shows, returned directly: tier composition, confidence distribution, exposure per category and the top concerns, with a coverage block saying how representative it is.

### When to use

Use for how brand-safe a network's catalogue is as a whole and where its exposure sits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/suitability-publisher" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Publisher slug (for example iheartpodcasts, bbc-radio-4) or id, as carried on a podcast record's publisher. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "publisher": {},
  "tier_breakdown": {},
  "confidence_breakdown": {},
  "category_breakdown": [],
  "top_concerns": [],
  "coverage": {},
  "last_evaluated_at": "<last_evaluated_at>"
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/suitability-publisher.json`](../../../catalog/models/particle/suitability-publisher.json) · Store page: https://www.sandbase.ai/model/particle/suitability-publisher
