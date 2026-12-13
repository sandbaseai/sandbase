# CarGurus List Models API: pricing, parameters and code examples

`cargurus/list-models` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After list_makes or suggest_vehicles, to pick the model entity_id for search_listings or model_owner_reviews.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/list-models", "make_id": "m7"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/list-models', {'make_id': 'm7'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/list-models", {
  "make_id": "m7"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/list-models", sandbase.Params{
	"make_id": "m7",
})
```

Same call via the path form: `POST /v1/api/cargurus/list-models` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make_id` | string | yes | Make ontology id, e.g. m7 (Toyota); the bare number 7 is accepted too. Pattern: ^m?[0-9]{1,9}$.  |
| `new_or_used` | string |  | Default USED.  |

## Details

List the models of one make on CarGurus (popular and other), with their ontology ids (d<n>) and make_model_trim_paths. An unknown make id is not_found.

### When to use

After list_makes or suggest_vehicles, to pick the model entity_id for search_listings or model_owner_reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/list-models" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"make_id": "m7"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `make_id` | string | Yes | Make ontology id, e.g. m7 (Toyota); the bare number 7 is accepted too. Pattern: ^m?[0-9]{1,9}$. |
| `new_or_used` | string | No | Default USED. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 68,
  "make_id": "m7",
  "models": [
    {
      "make_model_trim_paths": [
        "m7"
      ],
      "model_id": "d290",
      "name": "4Runner",
      "popular": true
    }
  ],
  "new_or_used": "USED",
  "observed_at_ms": 1791172149138,
  "source_url": "https://www.cargurus.com/api/vehicle-discovery-service/v2/makes/7/models?locale=en_US&newOrUsed=USED&origin=SRP&devicePlatform=DESKTOP"
}
```

### Notes

- Data comes from CarGurus through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/list-models.json`](../../../catalog/models/cargurus/list-models.json) · Store page: https://www.sandbase.ai/model/cargurus/list-models
