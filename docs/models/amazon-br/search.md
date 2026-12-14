# Amazon Brazil Search API: pricing, parameters and code examples

`amazon-br/search` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating count, Prime badge, sponsored flag and product URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/search", "query": "echo dot"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/search', {'query': 'echo dot'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/search", {
  "query": "echo dot"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/search", sandbase.Params{
	"query": "echo dot",
})
```

Same call via the path form: `POST /v1/api/amazon-br/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Search keywords, as typed in the Amazon.com.br search box.  |

## Details

This API queries Amazon.com.br search results by keyword and returns a single page of product listings. Each result includes the product ASIN, title, pricing in Brazilian Real (BRL), customer ratings, delivery messaging, and product page URLs.

### Use cases

- Monitor competitor pricing and discount amounts on Amazon Brazil for target search queries.
- Track search visibility and sponsored ad placements for specific product keywords.
- Identify top-rated products and best-seller badges within targeted product categories in Brazil.
- Collect ASINs from search queries to feed downstream product detail tracking pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "echo dot"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page. |
| `query` | string | Yes | Search keywords, as typed in the Amazon.com.br search box. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 48,
  "country": "BR",
  "has_more": true,
  "next_page": 2,
  "observed_at_ms": 1797167725985,
  "page": 1,
  "query": "echo dot",
  "results": [
    {
      "asin": "B09B8VGCR8",
      "badge": "Escolha da Amazon",
      "delivery_text": "Entrega GRÁTIS: Hoje no seu primeiro pedido",
      "image_url": "https://m.media-amazon.com/images/I/71xoR4A6q-L._AC_UL320_.jpg",
      "list_price": {
        "amount": 649,
        "currency": "BRL",
        "display": "R$ 649,00"
      },
      "price": {
        "amount": 389,
        "currency": "BRL",
        "display": "R$ 389,00"
      },
      "prime": false,
      "rating": 4.8,
      "rating_count": 99797,
      "sponsored": false,
      "title": "Echo Dot Smart speaker com Alexa, som vibrante e potente, Wi-Fi e Bluetooth | Cor Preta, com Acesso Antecipado à Alexa+",
      "url": "https://www.amazon.com.br/dp/B09B8VGCR8"
    }
  ],
  "url": "https://www.amazon.com.br/s?k=echo+dot&page=1"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of product results returned on the current search page. |
| `has_more` | A boolean indicating whether additional result pages are available for the query. |
| `next_page` | The page number for the subsequent page of search results, or null if no further pages exist. |
| `results[].asin` | The standard Amazon 10-character unique product identifier. |
| `results[].title` | The full product title text as listed on the Amazon.com.br search page. |
| `results[].rating` | The average customer review rating on a scale from 1.0 to 5.0. |
| `results[].sponsored` | A boolean flag indicating whether the listing is a paid sponsored ad placement. |
| `results[].badge` | Promotional tag text assigned by Amazon, such as 'Mais vendido' or 'Escolha da Amazon'. |

### Notes

- Pagination is controlled using the `page` parameter, supporting values from 1 to 20.
- Pass keywords directly via the `query` field exactly as entered in the Amazon.com.br search bar.
- Use the extracted `asin` to retrieve detailed item data using [amazon-br/product](/apis/amazon-br/product) or view seller listings via [amazon-br/offer](/apis/amazon-br/offer).
- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/search.json`](../../../catalog/models/amazon-br/search.json) · Store page: https://www.sandbase.ai/model/amazon-br/search
