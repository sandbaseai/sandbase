# Reclame Aqui Complaint API: pricing, parameters and code examples

`reclame-aqui/complaint` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read one complaint's text, the company reply and the consumer's evaluation.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/complaint"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/complaint', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/complaint", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/complaint", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/complaint` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Complaint page URL https://www.reclameaqui.com.br/<company-shortname>/<slug>_<complaintId>/. Either url, or company_shortname and complaint_id, is required.  |
| `complaint_id` | string |  | 16-character complaint id (the suffix after the last underscore in the page URL). Pattern: ^[A-Za-z0-9_-]{16}$.  |
| `company_shortname` | string |  | Company shortname.  |

## Details

One public complaint by page URL or by company shortname plus complaint id (SSR complaint page, ComplaintReadingClient island props): title, full public text, status, solved/evaluated flags, consumer score and 'would deal again' answer, location, problem/product/category, every public interaction (company ANSWER, consumer FINAL_ANSWER and others) with its text and date, and a company summary with its current reputation. Unknown ids are not_found.

### When to use

Read one complaint's text, the company reply and the consumer's evaluation. Ids and URLs come from company_complaints or search_complaints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/complaint" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_shortname` | string | No | Company shortname. |
| `complaint_id` | string | No | 16-character complaint id (the suffix after the last underscore in the page URL). Pattern: ^[A-Za-z0-9_-]{16}$. |
| `url` | string | No | Complaint page URL https://www.reclameaqui.com.br/<company-shortname>/<slug>_<complaintId>/. Either url, or company_shortname and complaint_id, is required. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "company": {
    "id": "29266",
    "name": "Magazine Luiza - Loja Online",
    "reputation": "RA1000",
    "score": 8.3,
    "shortname": "magazine-luiza-loja-online",
    "url": "https://www.reclameaqui.com.br/empresa/magazine-luiza-loja-online/"
  },
  "country": "BR",
  "created": "2026-09-20T19:55:34.000Z",
  "deal_again": true,
  "description": "Cancelamento de compra! Recebi o produto dia 02/09 solicitei cancelamento pois nãos gostei dia 08:09 até hoje não houve o cancelamento o produto já foi receb...",
  "evaluated": true,
  "id": "vsmgTXfXsbIl9vqB",
  "interactions": [
    {
      "created": "2026-09-21T11:31:27",
      "id": "FiY73QGfFEyjNHbl",
      "message": "Olá, [nome], espero que esteja tudo bem!<br /><br />Meu nome é Maria Eduarda e faço parte da equipe Magalu, fiquei responsável por te ajudar a resolver a sua...",
      "type": "ANSWER"
    }
  ],
  "language": "pt-BR",
  "legacy_id": 259571877,
  "observed_at_ms": 1790047704061,
  "problem_type": {
    "id": "0000000000001227",
    "name": "Não consigo cancelar"
  },
  "product_type": {
    "id": null,
    "name": "Produto"
  },
  "score": 10,
  "solved": true,
  "status": "SOLVED",
  "title": "Não cancelaram minha compra e não fizeram o reembolso",
  "url": "https://www.reclameaqui.com.br/magazine-luiza-loja-online/nao-cancelaram-minha-compra-e-nao-fizeram-o-reembolso_vsmgTXfXsbIl9vqB/",
  "user_city": "São Paulo",
  "user_state": "SP"
}
```

### Notes

- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/complaint.json`](../../../catalog/models/reclame-aqui/complaint.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/complaint
