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

This endpoint returns paginated public complaints filed against a company on Reclame Aqui, ordered newest first with breakdown facets for categories, products, and problems. It requires either a numeric company identifier or a profile shortname, and accepts optional tab status and facet filters. Responses include complaint text previews, status flags, timestamps, and consumer ratings.

### Use cases

- Monitor newly filed consumer complaints against a specific business in near real time.
- Track resolution status by filtering complaints across answered, unanswered, solved, and unsolved tabs.
- Identify recurring product defects and delivery issues using company problem and product facet counts.
- Retrieve direct URLs and IDs to fetch complete complaint details through downstream lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reclame-aqui/company-complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "29266"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
      "created": "2026-12-14T12:36:04",
      "deal_again": null,
      "description": "Comprei um aparelho telefone celular no dia 08/12 para minha mãe, que está sem. Como trabalho e meu filho fez uma cirurgia nesse dia, pedi pra entregar no me...",
      "evaluated": false,
      "id": "IUpEWJCOsOkb-Kmm",
      "interaction_count": 0,
      "legacy_id": 267281575,
      "modified": "2026-12-14T12:36:16",
      "problem_type_id": null,
      "product_type_id": null,
      "score": null,
      "solved": false,
      "status": "PENDING",
      "title": "Celular comprado não entregue",
      "url": "https://www.reclameaqui.com.br/magazine-luiza-loja-online/celular-comprado-nao-entregue_IUpEWJCOsOkb-Kmm/",
      "user_city": "Juiz de Fora",
      "user_state": "MG"
    }
  ],
  "count": 10,
  "country": "BR",
  "facets": {
    "categories": [
      {
        "count": 140421,
        "id": "0000000000000060",
        "name": "Eletrodomésticos"
      }
    ],
    "problems": [
      {
        "count": 225891,
        "id": "0000000000000001",
        "name": "Atraso na entrega"
      }
    ],
    "products": [
      {
        "count": 102470,
        "id": "0000000000000000",
        "name": "Outro Tipo de produto/Serviço"
      }
    ]
  },
  "language": "pt-BR",
  "next_page": 2,
  "observed_at_ms": 1797262641869,
  "page": 1,
  "page_size": 10,
  "status": "all",
  "total": 1106351,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_id` | The numeric identifier of the company whose complaints are listed. |
| `complaints[].id` | The opaque string identifier for the complaint. |
| `complaints[].legacy_id` | The integer complaint identifier used in older platform endpoints. |
| `complaints[].created` | The ISO 8601 local timestamp when the complaint was submitted, without a timezone offset. |
| `complaints[].status` | The current processing status of the complaint, such as PENDING or ANSWERED. |
| `complaints[].url` | The full public web URL of the complaint on Reclame Aqui. |
| `facets.problems[].name` | The label describing a specific problem type associated with the company's complaints. |
| `next_page` | The 1-based index of the subsequent page, or null if there are no more pages. |
| `warnings` | An array of system warnings detailing list truncation, upstream challenge fallbacks, or skipped items. |

### Notes

- Pass either `company_id` (retrievable via [reclame-aqui/search-companies](/apis/reclame-aqui/search-companies) or [reclame-aqui/company](/apis/reclame-aqui/company)) or `shortname` to identify the merchant.
- The underlying API serves a sliding window of the newest 255 complaints; pagination offsets equal to or beyond 255 yield an `upstream_window` warning rather than an empty result set.
- Date filters (`created_from` and `created_to`) take `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SS` in the site's local time, but they filter within the returned set and do not shift the 255-complaint window backwards.
- To retrieve the full body and responses for an item, use the `id` with [reclame-aqui/complaint](/apis/reclame-aqui/complaint).
- Data comes from Reclame Aqui and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reclame-aqui/company-complaints.json`](../../../catalog/models/reclame-aqui/company-complaints.json) · Store page: https://www.sandbase.ai/model/reclame-aqui/company-complaints
