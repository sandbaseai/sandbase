# Reclame Aqui Company Complaints API: pricing, parameters and code examples

`reclame-aqui/company-complaints` · data API · Reclame Aqui · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List or paginate a company's complaints.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reclame-aqui/company-complaints"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reclame-aqui/company-complaints', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("reclame-aqui/company-complaints", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "reclame-aqui/company-complaints", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/reclame-aqui/company-complaints` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number.  |
| `status` | string |  | Site tab: all (ultimas), unanswered (nao respondidas), answered (respondidas), evaluated (avaliadas), solved (resolvidas), unsolved (nao resolvidas).  |
| `category` | string |  | Category id from facets.categories. Pattern: ^-?[0-9]{1,16}$.  |
| `page_size` | number |  | Logical page size. Requests larger than ten are assembled from upstream batches of at most ten, preserving the page offset.  |
| `shortname` | string |  | Profile slug; resolved to its current company id with one extra request.  |
| `company_id` | string |  | Numeric or opaque company id from company.id or search_companies.companies[].id. Either company_id or shortname is required; do not substitute legacy_id. Pattern: ^[A-Za-z0-9_-]{1,64}$.  |
| `created_to` | string |  | Inclusive upper bound on complaint created time. YYYY-MM-DD is the end of that day. Same 255-row window as created_from. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,9})?)?$.  |
| `created_from` | string |  | Inclusive lower bound on complaint created time. YYYY-MM-DD is the start of that day (the stamps are the site's local time, no offset). Applied to the rows returned. companyComplains still only serves the newest 255…  |
| `problem_type` | string |  | Problem type id from facets.problems. Pattern: ^-?[0-9]{1,16}$.  |
| `product_type` | string |  | Product type id from facets.products. Pattern: ^-?[0-9]{1,16}$.  |

## Details

One page of a company's public complaints (iosearch companyComplains), newest first, with the site's tabs: all, unanswered (nao respondidas), answered (respondidas), evaluated (avaliadas), solved (resolvidas) and unsolved (nao resolvidas), plus optional category, product type and problem type filters whose ids come from the facets in the response. Each complaint carries id, title, masked public text, status, solved/evaluated flags, consumer score, location, created date and its page URL. Takes the numeric company id or resolves a shortname first. When Cloudflare challenges the complaints API, the all, answered, evaluated, solved and unsolved tabs are served from the site's complaints list pages (same fields, a source_fallback warning). The answered tab is the page's respondidas list, `?status=ANSWERED` (answered and not yet evaluated). The unanswered tab has no list page; when companyComplains is challenged it is read from the site's search index for common words, merged newest first (index_fallback warning, partial coverage, total a lower bound). If the index is challenged too it fails upstream_blocked, retryable after 10 s. A remaining block on any other tab is upstream_blocked, retryable after 10 s. If the call deadline runs out between list pages, the rows read so far are returned with partial coverage and a deadline_partial warning. An unparseable complaint is skipped and named (skipped_complaint); the rest of the page is returned. A short list page is not the end of the list while more rows exist. companyComplains serves only the newest 255 complaints: offset >= 255 is an upstream_window warning, not no_results. created_from and created_to (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS, inclusive) are sent as createdFrom/createdTo and, if that 500s, applied to the rows returned. They do not move the 255-row window. A page reaching a complaint older than created_from has no next_page. Warnings are also returned in data.warnings.

### When to use

List or paginate a company's complaints. Pass company_id from search_companies or company (or shortname). Use page for the next page while next_page is set.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/company-complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Category id from facets.categories. Pattern: ^-?[0-9]{1,16}$. |
| `company_id` | string | No | Numeric or opaque company id from company.id or search_companies.companies[].id. Either company_id or shortname is required; do not substitute legacy_id. Pattern: ^[A-Za-z0-9_-]{1,64}$. |
| `created_from` | string | No | Inclusive lower bound on complaint created time. YYYY-MM-DD is the start of that day (the stamps are the site's local time, no offset). Applied to the rows returned. companyComplains still only serves the newest 255 complaints, so this does not reach older history. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,9})?)?$. |
| `created_to` | string | No | Inclusive upper bound on complaint created time. YYYY-MM-DD is the end of that day. Same 255-row window as created_from. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,9})?)?$. |
| `page` | number | No | 1-based page number. |
| `page_size` | number | No | Logical page size. Requests larger than ten are assembled from upstream batches of at most ten, preserving the page offset. |
| `problem_type` | string | No | Problem type id from facets.problems. Pattern: ^-?[0-9]{1,16}$. |
| `product_type` | string | No | Product type id from facets.products. Pattern: ^-?[0-9]{1,16}$. |
| `shortname` | string | No | Profile slug; resolved to its current company id with one extra request. |
| `status` | string | No | Site tab: all (ultimas), unanswered (nao respondidas), answered (respondidas), evaluated (avaliadas), solved (resolvidas), unsolved (nao resolvidas). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_id": "29266",
  "company_name": "Magazine Luiza - Loja Online",
  "company_shortname": "magazine-luiza-loja-online",
  "complaints": [
    {
      "category_id": null,
      "company_id": "29266",
      "company_name": "Magazine Luiza - Loja Online",
      "company_shortname": "magazine-luiza-loja-online",
      "created": "2026-09-22T00:06:49",
      "deal_again": null,
      "description": "<br/>Fiz uma compra dia 05/09 ,e no dia 11/09 foi cancelado a compra mas até agora nada do meu reembolso",
      "evaluated": false,
      "id": "clOOck1KWrpbbqp4",
      "interaction_count": 0,
      "legacy_id": 259695969,
      "modified": "2026-09-22T00:20:35",
      "problem_type_id": null,
      "product_type_id": null,
      "score": null,
      "solved": false,
      "status": "PENDING",
      "title": "Reembolso",
      "url": "https://www.reclameaqui.com.br/magazine-luiza-loja-online/reembolso_clOOck1KWrpbbqp4/",
      "user_city": "Embu das Artes",
      "user_state": "SP"
    }
  ],
  "count": 3,
  "country": "BR",
  "facets": {
    "categories": [
      {
        "count": 135687,
        "id": "0000000000000060",
        "name": "Eletrodomésticos"
      }
    ],
    "problems": [
      {
        "count": 223660,
        "id": "0000000000000001",
        "name": "Atraso na entrega"
      }
    ],
    "products": [
      {
        "count": 102449,
        "id": "0000000000000000",
        "name": "Outro Tipo de produto/Serviço"
      }
    ]
  },
  "language": "pt-BR",
  "next_page": 2,
  "observed_at_ms": 1790047693799,
  "page": 1,
  "page_size": 3,
  "status": "all",
  "total": 1078185
}
```

### Notes

- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company-complaints.json`](../../../catalog/models/reclame-aqui/company-complaints.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company-complaints
