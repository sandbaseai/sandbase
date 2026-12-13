# CarGurus Suggest Vehicles API: pricing, parameters and code examples

`cargurus/suggest-vehicles` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To turn a vehicle name typed by a user into the entity_id / make_model_trim_paths that search_listings and model_owner_reviews take.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/suggest-vehicles", "query": "toyota cam"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/suggest-vehicles', {'query': 'toyota cam'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/suggest-vehicles", {
  "query": "toyota cam"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/suggest-vehicles", sandbase.Params{
	"query": "toyota cam",
})
```

Same call via the path form: `POST /v1/api/cargurus/suggest-vehicles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Free text, at least 2 characters, e.g. 'toyota cam', 'f-150', 'civic si'.  |
| `new_or_used` | string |  | Inventory the suggestions are drawn from. Default USED.  |

## Details

Resolve free text (e.g. 'toyota cam') to CarGurus make, make/model and make/model/trim suggestions with their ontology entity ids and make_model_trim_paths, as the site's search box does.

### When to use

To turn a vehicle name typed by a user into the entity_id / make_model_trim_paths that search_listings and model_owner_reviews take.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/suggest-vehicles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "toyota cam"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `new_or_used` | string | No | Inventory the suggestions are drawn from. Default USED. |
| `query` | string | Yes | Free text, at least 2 characters, e.g. 'toyota cam', 'f-150', 'civic si'. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 50,
  "new_or_used": "USED",
  "observed_at_ms": 1791172139154,
  "query": "toyota cam",
  "source_url": "https://www.cargurus.com/api/vehicle-discovery-service/v2/search/suggestions?query=toyota+cam&countryCode=UNITED_STATES&locale=en_US&newOrUsed=USED&origin=SR...",
  "suggestions": [
    {
      "entity_id": "d292",
      "label": "Toyota Camry",
      "make_model_trim_paths": [
        "m7/d292"
      ],
      "trim_name": null,
      "type": "MakeModel"
    }
  ]
}
```

### Notes

- Data comes from CarGurus through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/suggest-vehicles.json`](../../../catalog/models/cargurus/suggest-vehicles.json) · Store page: https://www.sandbase.ai/model/cargurus/suggest-vehicles
