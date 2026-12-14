# bol.com Search API: pricing, parameters and code examples

`bol/search` · data API · bol.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand, EUR price and reference price, buy-box seller, rating and review count, delivery text and date,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bol/search", "query": "catan"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bol/search', {'query': 'catan'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bol/search", {
  "query": "catan"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bol/search", sandbase.Params{
	"query": "catan",
})
```

Same call via the path form: `POST /v1/api/bol/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Search keywords as typed in the bol.com search box (Dutch works best).  |

## Details

This API searches the bol.com Dutch storefront using keyword queries and returns a paginated list of matching products. Each result includes details such as product identifiers, titles, pricing, seller details, delivery estimates, and review scores. Requests require a search query and accept an optional page number.

### Use cases

- Track buy-box ownership and identify third-party sellers across search result pages.
- Analyze product review ratings, counts, and delivery availability for category keywords.
- Retrieve product IDs to fetch detailed item data via the bol.com product API.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bol/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "catan"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page. |
| `query` | string | Yes | Search keywords as typed in the bol.com search box (Dutch works best). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 24,
  "country": "NL",
  "has_more": true,
  "max_page": 7,
  "next_input": {
    "page": 2,
    "query": "catan"
  },
  "observed_at_ms": 1797167742941,
  "page": 1,
  "query": "catan",
  "results": [
    {
      "availability_text": "Op voorraad. Voor 23:59 uur besteld, morgen in huis",
      "available": true,
      "brand": "999 Games",
      "currency": "EUR",
      "delivery_date": "2026-12-14",
      "ean": null,
      "id": "9300000407574438",
      "image_url": "https://media.s-bol.com/YOlE02vVqW50/pZ1KlRX/550x582.jpg",
      "list_price": null,
      "list_price_label": null,
      "price": 44.99,
      "rating": 4.7,
      "review_count": 1369,
      "seller": "bol",
      "seller_id": "0",
      "sponsored": false,
      "title": "999 Games - CATAN: Basisspel - Bordspel - Het populaire handelsspel - 15+ spellenprijzen wereldwijd - Gezelschapsspel - Familiespel",
      "url": "https://www.bol.com/nl/nl/p/999-games-catan-basisspel-bordspel-vernieuwde-versie/9300000407574438/"
    }
  ],
  "total": 162,
  "url": "https://www.bol.com/nl/nl/s/?searchtext=catan"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of product results returned on the current page. |
| `max_page` | The maximum number of accessible result pages available for this query. |
| `next_input.page` | The page number to pass in subsequent requests to retrieve the next set of results. |
| `results[].id` | The unique product identifier assigned by bol.com. |
| `results[].rating` | The average customer review rating on a scale from 1 to 5. |
| `results[].delivery_date` | The estimated delivery date formatted as YYYY-MM-DD. |
| `results[].seller` | The name of the seller currently holding the buy box (for example, "bol"). |
| `results[].sponsored` | A boolean indicating whether the search listing is a paid advertisement. |

### Notes

- Search terms yield the most accurate results when provided in Dutch.
- Results are capped by `max_page` (up to 20 pages maximum), and subsequent pages can be requested using the parameters provided in `next_input`.
- To look up full item details using `results[].id`, use the [bol/product](/apis/bol/product) API.
- Data comes from bol.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bol/search.json`](../../../catalog/models/bol/search.json) · Store page: https://www.sandbase.ai/model/bol/search
