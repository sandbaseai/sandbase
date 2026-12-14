# Particle Companies Search API: pricing, parameters and code examples

`particle/companies-search` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to resolve a company by name, ticker, domain, CIK or Wikidata QID to the slug every company capability takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/companies-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Company name, case-insensitive partial match.  |
| `cik` | string |  | SEC CIKs, comma-separated.  |
| `ids` | string |  | Bulk get: comma-separated slugs, domains or ids, up to 100. Other filters and paging are ignored when set.  |
| `qid` | string |  | Wikidata QIDs, comma-separated.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `domain` | string |  | Company domains, comma-separated.  |
| `ticker` | string |  | Stock ticker symbols, comma-separated.  |
| `entity_id` | string |  | Knowledge-graph entity slugs or ids, comma-separated.  |
| `updated_after` | string |  | Only companies updated after this ISO 8601 date or date-time.  |

## Details

Returns company profiles and associated identifiers matching query filters or identifier lookups. It accepts search parameters such as text queries, domains, stock tickers, SEC CIKs, Wikidata QIDs, or bulk ID lists. The resulting slugs can be used to query downstream endpoints across company capabilities.

### Use cases

- Resolve a stock ticker or company domain to a standardized company slug.
- Map SEC CIK identifiers or Wikidata QIDs to Particle company records.
- Perform bulk lookups of company records by comma-separated domain names or IDs.
- Retrieve company metadata before fetching advertising details in [particle/advertising-company](/apis/particle/advertising-company).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | No | Company name, case-insensitive partial match. |
| `ids` | string | No | Bulk get: comma-separated slugs, domains or ids, up to 100. Other filters and paging are ignored when set. |
| `ticker` | string | No | Stock ticker symbols, comma-separated. |
| `domain` | string | No | Company domains, comma-separated. |
| `cik` | string | No | SEC CIKs, comma-separated. |
| `qid` | string | No | Wikidata QIDs, comma-separated. |
| `entity_id` | string | No | Knowledge-graph entity slugs or ids, comma-separated. |
| `updated_after` | string | No | Only companies updated after this ISO 8601 date or date-time. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "description": "Getty Images Holdings Inc. is a visual content creator and marketplace that offers a full range of content solutions. Through its Getty Images, Stock, and Un...",
      "id": "iyCWpOiKZPw0xQFPEWlhT",
      "identifiers": {
        "cik": "0001898496",
        "domain": "gettyimages.com",
        "entity": {
          "description": "Media company",
          "id": "GoNEppjBPu4J",
          "image_url": "https://cdn.particle.pro/url/media/kge/m/01wxvs/b4d8e74dad2ed8e6071494d330892a812e02ad533999f8095bf6fa934fdb16f9",
          "name": "Getty Images",
          "slug": "getty-images",
          "type": {
            "name": "Company",
            "slug": "company"
          },
          "wikipedia_url": "https://en.wikipedia.org/wiki/Getty_Images"
        },
        "qid": "Q1520122",
        "ticker": "GETY"
      },
      "name": "Getty Images",
      "slug": "getty-images",
      "updated_at": "2026-09-06T07:23:07.972137Z"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional records are available beyond the current page. |
| `data[].id` | The unique internal identifier for the company record. |
| `data[].name` | The full name of the company. |
| `data[].slug` | The URL-friendly identifier used to reference the company in related API endpoints. |
| `data[].description` | A textual summary or business description of the company. |
| `data[].updated_at` | The ISO 8601 timestamp representing when the company record was last updated. |
| `data[].identifiers.domain` | The primary web domain associated with the company. |
| `data[].identifiers.ticker` | The stock ticker symbol representing the company on public exchanges. |
| `data[].identifiers.entity.wikipedia_url` | The full URL to the corresponding Wikipedia article in the knowledge graph. |

### Notes

- Setting the `ids` parameter supports up to 100 comma-separated slugs, domains, or IDs and causes all other filters and pagination parameters to be ignored.
- Pagination uses the opaque `cursor` string and `limit` parameter; pass the same filter values along with the cursor to advance through pages.
- Company slugs returned by this endpoint can be used directly with [particle/advertising-company](/apis/particle/advertising-company) and [particle/companies-competitors](/apis/particle/companies-competitors).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-search.json`](../../../catalog/models/particle/companies-search.json) · Store page: https://www.sandbase.ai/model/particle/companies-search
