# Reclame Aqui Company API: pricing, parameters and code examples

`reclame-aqui/company` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/company"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/company', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/company", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/company", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Profile URL such as https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/ (any sub-path of the profile is accepted).  |
| `shortname` | string |  | Profile slug, e.g. magazine-luiza-loja-online. Either shortname or url is required.  |

## Details

This API retrieves a company's full profile and reputation metrics from Reclame Aqui using its shortname slug or profile URL. The response includes business identity details like CNPJ, address, and category segments, alongside both current headline reputation scores and historical performance windows. If an unknown shortname or URL is provided, the API returns a not found status.

### Use cases

- Verify business registration numbers (CNPJ) and physical addresses for Brazilian merchants.
- Monitor six-month and annual customer satisfaction scores, resolution rates, and deal-again percentages.
- Populate vendor due diligence reports with official consumer complaint volumes and response performance.
- Classify companies into their primary and secondary business segments within the Brazilian market.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shortname": "magazine-luiza-loja-online"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shortname` | string | No | Profile slug, e.g. magazine-luiza-loja-online. Either shortname or url is required. |
| `url` | string | No | Profile URL such as https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/ (any sub-path of the profile is accepted). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": {
    "city": "FRANCA",
    "neighborhood": "CENTRO",
    "route": "DA FRANCA, 1465",
    "state": "SP",
    "zip_code": "14400490"
  },
  "cnpj": "47960950000121",
  "cnpj_validated": true,
  "complaint_count": 59859,
  "complaints_url": "https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/lista-reclamacoes/",
  "contact_url": "https://www.magazineluiza.com.br/central-de-atendimento/",
  "country": "BR",
  "created": "2008-07-28T00:01:00",
  "description": "O Magazine Luiza é uma empresa que tem o varejo na alma. Somos uma plataforma digital com pontos físicos e calor humano, e damos acesso à tecnologia que dese...",
  "fantasy_name": "Magazine Luiza - Loja Online",
  "has_sub_brands": false,
  "id": "29266",
  "indexes": [
    {
      "answered_rate": 93.2,
      "average_answer_time": 914371.1281793708,
      "consumer_score": 7.13,
      "deal_again_rate": 74.4,
      "end": "2026-11-30T23:59:59",
      "has_stamp": false,
      "score": 8.2,
      "solved_rate": 89.6,
      "start": "2026-06-01T00:00:00",
      "status": "GREAT",
      "total_answered": 49774,
      "total_complaints": 53422,
      "total_complaints_30d": 13313,
      "total_evaluated": 27883,
      "total_not_answered": 3161,
      "window": "SIX_MONTHS"
    }
  ],
  "language": "pt-BR",
  "legacy_id": 29266,
  "logo": "https://raichu-uploads.s3.amazonaws.com/logo_magazine-luiza-loja-online_asIky4.png",
  "main_segment": {
    "id": "31",
    "shortname": "varejo",
    "title": "Varejo"
  },
  "modified": "2026-12-13T15:15:19",
  "name": "Magazine Luiza - Loja Online",
  "observed_at_ms": 1797262639151,
  "phones": [
    "0800 310 0002"
  ],
  "previous_names": [
    "Magalu"
  ],
  "reputation": {
    "answered_rate": 93.2,
    "average_answer_time": 914371.1281793708,
    "consumer_score": 7.13,
    "deal_again_rate": 74.4,
    "end": "2026-11-30T23:59:59",
    "has_stamp": false,
    "score": 8.2,
    "solved_rate": 89.6,
    "start": "2026-06-01T00:00:00",
    "status": "GREAT",
    "total_answered": 49774,
    "total_complaints": 53422,
    "total_complaints_30d": 13313,
    "total_evaluated": 27883,
    "total_not_answered": 3161,
    "window": "SIX_MONTHS"
  },
  "secondary_segments": [
    {
      "id": "159MzpScABSe7kAS",
      "shortname": "marketplaces",
      "title": "Marketplaces"
    }
  ],
  "shortname": "magazine-luiza-loja-online",
  "status": "ACTIVE",
  "url": "https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/",
  "verified_label": "DONT_SHOW",
  "website": "http://www.magazineluiza.com.br"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cnpj` | The company's Brazilian tax identification number (CNPJ) formatted as a 14-digit numeric string. |
| `status` | The account status of the business on the platform, such as ACTIVE. |
| `complaint_count` | The lifetime count of complaints registered against this company. |
| `reputation.score` | The headline reputation score on a 0 to 10 scale for the primary evaluation window. |
| `reputation.status` | The platform's reputation rating tier, such as GREAT or RA1000. |
| `reputation.solved_rate` | The percentage of complaints resolved by the business during the specified window. |
| `reputation.average_answer_time` | The average time taken to reply to a complaint, expressed in seconds. |
| `indexes[].window` | The reporting timeframe for the historical metrics, such as SIX_MONTHS, TWELVE_MONTHS, or LAST_YEAR. |
| `main_segment.shortname` | The identifier slug for the company's primary business category. |

### Notes

- Requests require either a valid `shortname` slug or a complete `url`; any sub-path of an official profile URL is accepted.
- If the company slug does not correspond to an existing profile, the API returns a `not_found` error.
- You can discover valid company slugs by querying the [reclame-aqui/search-companies](/apis/reclame-aqui/search-companies) endpoint.
- To review the individual complaints that feed these reputation scores, use [reclame-aqui/company-complaints](/apis/reclame-aqui/company-complaints).
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company.json`](../../../catalog/models/reclame-aqui/company.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company
