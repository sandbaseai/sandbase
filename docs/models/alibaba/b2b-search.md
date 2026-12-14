# Alibaba B2b Search API: pricing, parameters and code examples

`alibaba/b2b-search` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find wholesale products and suppliers in Alibaba's public keyword search (/trade/search, relevance-ranked, up to 48 offers per page with a few sponsored placements first).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-search", "query": "ceramic mug"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-search', {'query': 'ceramic mug'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/b2b-search", {
  "query": "ceramic mug"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/b2b-search", sandbase.Params{
	"query": "ceramic mug",
})
```

Same call via the path form: `POST /v1/api/alibaba/b2b-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Query.  |
| `cursor` | string |  | Opaque continuation token: pass next_cursor from a previous search response unchanged, with the same query (it also encodes which listing that response came from). Omit for the first page.  |
| `exact_model` | boolean |  | Keep only offers whose title contains every model or part-number token of the query (such as RS-365PH or i7-12700; case, hyphens, dots and spaces ignored, so RS 365PH matches). Offers removed are counted in…  |

## Details

This API retrieves wholesale product listings and supplier details from Alibaba's public keyword search. It requires a search query string and supports optional pagination cursors and model-matching filters. Responses include product IDs, titles, raw pricing text, minimum order quantities, and supplier metadata.

### Use cases

- Source potential wholesale suppliers and manufacturers by product keyword.
- Track competitor product listings and verify supplier storefront locations.
- Locate exact component or part numbers using title-based model token matching.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "ceramic mug"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Opaque continuation token: pass next_cursor from a previous search response unchanged, with the same query (it also encodes which listing that response came from). Omit for the first page. |
| `exact_model` | boolean | No | Keep only offers whose title contains every model or part-number token of the query (such as RS-365PH or i7-12700; case, hyphens, dots and spaces ignored, so RS 365PH matches). Offers removed are counted in dropped_by_model. Fails with not_found (issue no_exact_model_match at /exact_model) when it empties the first page, and with invalid_input when the query has no model token. Containment, so i7-12700 also keeps i7-12700K; it checks titles only, not compatibility. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "has_more": true,
  "model_tokens": [],
  "next_cursor": "p2",
  "observed_at_ms": 1797150521461,
  "page": 1,
  "query": "ceramic mug",
  "records": [
    {
      "display_currency": null,
      "display_price": "US $0.06-$0.65",
      "id": "1601672171754",
      "minimum_order_text": "1 box",
      "model_match": null,
      "supplier_country": "CN",
      "supplier_name": "Guangzhou Jinguan Printing Co., Ltd.",
      "title": "Ceramic Coffee Cup Set Paper Gift Box Rigid Cardboard Box For Birthday Gift Women Friend Housewarming Present",
      "url": "https://www.alibaba.com/product-detail/Ceramic-Coffee-Cup-Set-Paper-Gift_1601672171754.html"
    }
  ],
  "source_total": 185121,
  "source_url": "https://www.alibaba.com/premium/ceramic_mug.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].id` | Unique product identifier string on Alibaba. |
| `records[].title` | Listing title as displayed on Alibaba. |
| `records[].minimum_order_text` | Minimum order quantity as raw text, such as '1 box' or '1,000 pieces'. |
| `records[].supplier_name` | Business name of the supplier or manufacturer. |
| `records[].supplier_country` | Two-letter ISO country code of the supplier's registered location. |
| `records[].url` | Direct URL to the product listing page on Alibaba. |
| `next_cursor` | Opaque cursor string to pass into subsequent requests to retrieve the next page of results. |
| `has_more` | Boolean indicating whether additional result pages are available. |
| `source_total` | Estimated total number of listings matching the search term across the marketplace. |

### Notes

- Pagination is cursor-based; pass `next_cursor` into the `cursor` parameter alongside the original `query` to fetch successive pages up to page 50.
- Setting `exact_model` to true requires the query to contain model or part-number tokens and filters out non-matching listing titles; it returns an error if no model tokens exist or if the first page yields no matches.
- When primary search encounters anti-bot challenges or client-rendered pages, results automatically fall back to the sponsored premium listing URL with looser keyword matching.
- Data comes from Alibaba and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-search.json`](../../../catalog/models/alibaba/b2b-search.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-search
