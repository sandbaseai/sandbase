# Reclame Aqui Segment Ranking API: pricing, parameters and code examples

`reclame-aqui/segment-ranking` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Rank companies in a category, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves ranked lists of the best or worst companies within a specific industry segment on Reclame Aqui. It requires a main segment shortname and an optional sub-segment shortname, along with ranking type and pagination parameters. The returned data includes company ranks, reputation tiers, customer satisfaction scores, and complaint resolution metrics.

### Use cases

- Identify top-rated marketplace platforms in retail to inform partner selection.
- Track low-performing competitors within a specific industry category to identify customer service gaps.
- Benchmark a company's resolution rate and response rate against category peers.
- Build category leaderboard widgets showing the highest-rated customer service teams.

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

### Response fields

| Field | Meaning |
|---|---|
| `companies[].position` | The numerical ranking position of the company within the selected segment, starting at 1. |
| `companies[].reputation` | The Reclame Aqui reputation tier classification, such as RA1000 or GREAT. |
| `companies[].score` | The company's customer service rating on a scale from 0 to 10. |
| `companies[].answered_rate` | The percentage of complaints that the company has answered, represented as a number from 0 to 100. |
| `companies[].solved_rate` | The percentage of answered complaints that were resolved, represented as a number from 0 to 100. |
| `companies[].complaints_6m` | The total count of customer complaints registered against the company in the last 6 months. |
| `companies[].verified` | Boolean flag indicating whether the company has been verified by the platform. |
| `total` | The total number of companies ranked in this segment. |
| `next_page` | The 1-based index of the next page of results, or null if on the last page. |

### Notes

- Valid segment and sub-segment shortnames must be lowercase alphanumeric strings matching `^[a-z0-9-]{1,120}$`; discover available slugs using [reclame-aqui/segments](/apis/reclame-aqui/segments).
- The ranking order is controlled by the `type` parameter (such as `best`), and pagination uses 1-based `page` and `page_size` parameters.
- Unknown or invalid segment shortnames result in a `not_found` error response.
- To inspect individual complaint histories for a ranked company, use the [reclame-aqui/company-complaints](/apis/reclame-aqui/company-complaints) API with the company's `shortname`.
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/segment-ranking.json`](../../../catalog/models/reclame-aqui/segment-ranking.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/segment-ranking
