# Reclame Aqui Segments API: pricing, parameters and code examples

`reclame-aqui/segments` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/segments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/segments', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/segments", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/segments", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `main_segment` | string |  | Return only this main segment (shortname). Unknown shortnames are not_found. Pattern: ^[a-z0-9-]{1,120}$.  |

## Details

This API retrieves the complete category taxonomy tree used by Reclame Aqui, including main segments and their child sub-segments. It can return the entire hierarchy at once or filter by a specific main segment shortname.

### Use cases

- Look up valid main segment and sub-segment shortnames for querying segment rankings.
- Construct category-based navigation menus matching Reclame Aqui's industry structure.
- Map internal industry classifications to standard Reclame Aqui segment IDs and slugs.
- Extract public directory URLs for specific business categories on Reclame Aqui.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `main_segment` | string | No | Return only this main segment (shortname). Unknown shortnames are not_found. Pattern: ^[a-z0-9-]{1,120}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 33,
  "country": "BR",
  "language": "pt-BR",
  "observed_at_ms": 1797168194113,
  "segments": [
    {
      "children": [
        {
          "id": "mo5_N12cVs7TC11x",
          "shortname": "agencias-de-modelo",
          "title": "Agências de Modelo",
          "url": "https://www.reclameaqui.com.br/segmentos/agencias-de-atendimento-e-recrutamento/agencias-de-modelo/"
        }
      ],
      "id": "1",
      "shortname": "agencias-de-atendimento-e-recrutamento",
      "title": "Agências de Atendimento e Recrutamento"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of main segments returned in the response array. |
| `country` | Two-letter ISO country code associated with the taxonomy, such as BR. |
| `language` | Language and locale code for the returned titles, formatted as pt-BR. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the segment data was captured. |
| `segments[].id` | Unique numeric or alphanumeric identifier for the main segment. |
| `segments[].shortname` | URL-friendly slug for the main segment, used as a key in category filters. |
| `segments[].title` | Display title of the main segment in Portuguese. |
| `segments[].children[].id` | Unique identifier for the child sub-segment. |
| `segments[].children[].shortname` | URL-friendly slug for the sub-segment used to query specific segment rankings. |
| `segments[].children[].url` | Full Reclame Aqui directory URL for the sub-segment page. |

### Notes

- Use the optional `main_segment` parameter matching `^[a-z0-9-]{1,120}$` to filter the tree to a single top-level category.
- Passing an invalid or nonexistent `main_segment` shortname returns a not_found response.
- The returned shortname values serve as required category parameters for [reclame-aqui/segment-ranking](/apis/reclame-aqui/segment-ranking).
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/segments.json`](../../../catalog/models/reclame-aqui/segments.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/segments
