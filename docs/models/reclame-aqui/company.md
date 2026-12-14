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

One company's reputation profile by shortname or profile URL (iosite company/shortname): identity (name, fantasy name, CNPJ, status), description, website, contact URL, phones, address, segments, the headline 6-month reputation index (score, status, totals, response/solution/deal-again rates) and every published reputation window. Unknown shortnames are not_found.

### When to use

Look up a company's reputation and identity when you know its shortname (from search_companies or a pasted profile URL).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shortname` | string | No | Profile slug, e.g. magazine-luiza-loja-online. Either shortname or url is required. |
| `url` | string | No | Profile URL such as https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/ (any sub-path of the profile is accepted). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
      "answered_rate": 95,
      "average_answer_time": 1078115.0833086767,
      "consumer_score": 7.11,
      "deal_again_rate": 74.9,
      "end": "2026-08-31T23:59:59",
      "has_stamp": true,
      "score": 8.3,
      "solved_rate": 90.8,
      "start": "2026-03-01T00:00:00",
      "status": "RA1000",
      "total_answered": 54076,
      "total_complaints": 56901,
      "total_complaints_30d": 8276,
      "total_evaluated": 30924,
      "total_not_answered": 2187,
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
  "modified": "2026-09-21T10:32:49",
  "name": "Magazine Luiza - Loja Online",
  "observed_at_ms": 1790047688558,
  "phones": [
    "0800 310 0002"
  ],
  "previous_names": [
    "Magalu"
  ],
  "reputation": {
    "answered_rate": 95,
    "average_answer_time": 1078115.0833086767,
    "consumer_score": 7.11,
    "deal_again_rate": 74.9,
    "end": "2026-08-31T23:59:59",
    "has_stamp": true,
    "score": 8.3,
    "solved_rate": 90.8,
    "start": "2026-03-01T00:00:00",
    "status": "RA1000",
    "total_answered": 54076,
    "total_complaints": 56901,
    "total_complaints_30d": 8276,
    "total_evaluated": 30924,
    "total_not_answered": 2187,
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

### Notes

- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company.json`](../../../catalog/models/reclame-aqui/company.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company
