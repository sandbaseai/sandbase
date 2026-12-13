# CarGurus List Makes API: pricing, parameters and code examples

`cargurus/list-makes` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To enumerate makes or find a make's id for list_models and search_listings.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/list-makes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/list-makes', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/list-makes", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/list-makes", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cargurus/list-makes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `new_or_used` | string |  | Default USED.  |

## Details

List the vehicle makes CarGurus offers for used or new inventory, split into popular and other makes, with their ontology ids (m<n>) and logo URLs.

### When to use

To enumerate makes or find a make's id for list_models and search_listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/list-makes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `new_or_used` | string | No | Default USED. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 118,
  "makes": [
    {
      "image_url": "https://static1.cargurus.com/gfx/reskin/png/acura.png",
      "make_id": "m4",
      "name": "Acura",
      "popular": true
    }
  ],
  "new_or_used": "USED",
  "observed_at_ms": 1791172144131,
  "source_url": "https://www.cargurus.com/api/vehicle-discovery-service/v2/makes?locale=en_US&newOrUsed=USED&origin=SRP&devicePlatform=DESKTOP"
}
```

### Notes

- Data comes from CarGurus through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/list-makes.json`](../../../catalog/models/cargurus/list-makes.json) · Store page: https://www.sandbase.ai/model/cargurus/list-makes
