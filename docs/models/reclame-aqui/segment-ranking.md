# Reclame Aqui Segment Ranking API: pricing, parameters and code examples

`reclame-aqui/segment-ranking` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Rank companies in a category, e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/segment-ranking", "main_segment": "varejo", "sub_segment": "marketplaces"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/segment-ranking', {'main_segment': 'varejo', 'sub_segment': 'marketplaces'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/segment-ranking", {
  "main_segment": "varejo",
  "sub_segment": "marketplaces"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/segment-ranking", sandbase.Params{
	"main_segment": "varejo",
	"sub_segment": "marketplaces",
})
```

Same call via the path form: `POST /v1/api/reclame-aqui/segment-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number.  |
| `type` | string |  | Type.  |
| `page_size` | number |  | Page size.  |
| `sub_segment` | string | yes | Sub-segment shortname, e.g. marketplaces. Pattern: ^[a-z0-9-]{1,120}$.  |
| `main_segment` | string | yes | Main segment shortname, e.g. varejo. Pattern: ^[a-z0-9-]{1,120}$.  |

## Details

Best or worst companies of one segment (segments/api/ranking): ranked position, reputation status and score, solution and response rates, solved/unsolved complaint counts and the 6-month complaint count, with pagination. Segment shortnames come from segments. Unknown segments are not_found.

### When to use

Rank companies in a category, e.g. the best marketplaces (varejo/marketplaces) or the worst online courses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/segment-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"main_segment": "varejo", "sub_segment": "marketplaces"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `main_segment` | string | Yes | Main segment shortname, e.g. varejo. Pattern: ^[a-z0-9-]{1,120}$. |
| `page` | number | No | 1-based page number. |
| `page_size` | number | No | Page size. |
| `sub_segment` | string | Yes | Sub-segment shortname, e.g. marketplaces. Pattern: ^[a-z0-9-]{1,120}$. |
| `type` | string | No | Type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "companies": [
    {
      "answered_rate": 100,
      "complaints_6m": 117,
      "logo": "https://raichu-uploads.s3.amazonaws.com/logo_fid_fhCRFm.png",
      "main_segment": "varejo",
      "name": "FID",
      "position": 1,
      "reputation": "RA1000",
      "score": 9.2,
      "shortname": "fid",
      "solved_complaints": 91,
      "solved_rate": 98.9,
      "sub_segment": "marketplaces",
      "unsolved_complaints": 1,
      "url": "https://www.reclameaqui.com.br/empresa/fid/",
      "verified": true,
      "website": "https://www.fid.com.br"
    }
  ],
  "count": 10,
  "country": "BR",
  "language": "pt-BR",
  "main_segment": "varejo",
  "next_page": 2,
  "observed_at_ms": 1797168194138,
  "page": 1,
  "page_size": 10,
  "pages": 3,
  "sub_segment": "marketplaces",
  "total": 22,
  "type": "best",
  "url": "https://www.reclameaqui.com.br/segmentos/varejo/marketplaces/"
}
```

### Notes

- Data comes from Reclame Aqui through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/segment-ranking.json`](../../../catalog/models/reclame-aqui/segment-ranking.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/segment-ranking
