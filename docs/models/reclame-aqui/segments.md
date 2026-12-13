# Reclame Aqui Segments API: pricing, parameters and code examples

`reclame-aqui/segments` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy.

## Pricing

- **$0.01 per call** (USD)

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

The segment tree (iosearch segments/main): every main segment with its id, title and shortname and its sub-segments, optionally filtered to one main segment. Shortnames key segment_ranking and the /segmentos/ pages.

### When to use

Discover the main_segment/sub_segment pair for segment_ranking or browse Reclame Aqui's category taxonomy.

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

### Notes

- Data comes from Reclame Aqui through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/segments.json`](../../../catalog/models/reclame-aqui/segments.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/segments
