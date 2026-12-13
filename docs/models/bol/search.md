# bol.com Search API: pricing, parameters and code examples

`bol/search` · data API · bol.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand, EUR price and reference price, buy-box seller, rating and review count, delivery text and date,…

## Pricing

- **$0.01 per call** (USD)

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

Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand, EUR price and reference price, buy-box seller, rating and review count, delivery text and date, sponsored flag and URL, plus the input for the next page. Pages 1-20; bol.com itself serves at most max_page pages.

### When to use

Search bol.com (Dutch storefront) by keyword and return one result page (about 24 products): product id, title, brand, EUR price and reference price, buy-box seller, rating and review count, delivery text and date, sponsored flag and URL, plus the input for the next page. Pages 1-20; bol.com itself serves at most max_page pages.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "country": "NL",
  "has_more": true,
  "max_page": 7,
  "next_input": {
    "page": 2,
    "query": "catan"
  },
  "observed_at_ms": 1792807200000,
  "page": 1,
  "query": "catan",
  "results": [
    {
      "availability_text": "Op voorraad. Voor 23:59 uur besteld, maandag in huis",
      "available": true,
      "brand": "999 Games",
      "currency": "EUR",
      "delivery_date": "2026-10-26",
      "ean": null,
      "id": "1004004012362052",
      "image_url": "https://media.s-bol.com/3n2QVp1KOz2n/mZmwlAR/550x582.jpg",
      "list_price": 44.99,
      "list_price_label": "Adviesprijs",
      "price": 34.99,
      "rating": 4.7,
      "review_count": 1300,
      "seller": "bol",
      "seller_id": "0",
      "sponsored": false,
      "title": "999 Games - Catan - Basisspel - Bordspel - Het populaire handelsspel - 15+ spellenprijzen wereldwijd - Gezelschapsspel - Familiespel",
      "url": "https://www.bol.com/nl/nl/p/999games-catan-basisspel/1004004012362052/"
    }
  ],
  "total": 165,
  "url": "https://www.bol.com/nl/nl/s/?searchtext=catan"
}
```

### Notes

- Data comes from bol.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bol/search.json`](../../../catalog/models/bol/search.json) · Store page: https://www.sandbase.ai/model/bol/search
