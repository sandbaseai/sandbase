# IKEA Discover API: pricing, parameters and code examples

`ikea/discover` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover product cards on the first page of an IKEA category in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/), with prices in that market's…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/discover", "url": "https://www.ikea.com/us/en/cat/bookcases-10382/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ikea/discover', {'url': 'https://www.ikea.com/us/en/cat/bookcases-10382/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ikea/discover", {
  "url": "https://www.ikea.com/us/en/cat/bookcases-10382/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ikea/discover", sandbase.Params{
	"url": "https://www.ikea.com/us/en/cat/bookcases-10382/",
})
```

Same call via the path form: `POST /v1/api/ikea/discover` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical IKEA category URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to…  |

## Details

The IKEA Discover API extracts product listings shown on the first page of an IKEA category URL across global storefronts. It requires a canonical category URL for a supported country and language path, returning high-level product card details along with regional pricing. This endpoint provides partial collection results without supporting category filtering or pagination.

### Use cases

- Monitor introductory product prices within specific categories across international IKEA markets.
- Track catalog additions and product URLs displayed on the landing page of a department.
- Aggregate high-level customer ratings and review totals for featured category items.
- Harvest product URLs from category pages to feed into downstream product detail lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ikea/discover" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ikea.com/us/en/cat/bookcases-10382/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical IKEA category URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to www.ikea.com. No query or fragment. Pattern: ^(?:https://www\.ikea\.com/(?:ae/(?:ar/en)/at/(?:de/en)/au/en/be/(?:en/fr/nl)/bh/(?:ar/en)/ca/(?:en/fr)/ch/(?:de/en/fr/it)/cl/es/co/es/cz/(?:cs/en)/de/(?:de/en)/dk/da/ee/(?:en/et/ru)/eg/(?:ar/en)/es/(?:ca/en/es/eu/gl)/fi/(?:en/fi/sv)/fr/fr/gb/en/hr/hr/hu/hu/ie/en/il/he/in/en/it/it/jo/(?:ar/en)/jp/(?:en/ja)/kr/(?:en/ko)/kw/(?:ar/en)/lt/(?:en/lt/ru)/lv/(?:en/lv/ru)/ma/(?:ar/en/fr)/mx/(?:en/es)/my/(?:en/ms)/nl/(?:en/nl)/no/(?:en/no)/nz/en/om/(?:ar/en)/ph/en/pl/pl/pt/(?:en/pt)/qa/(?:ar/en)/ro/ro/rs/sr/sa/(?:ar/en)/se/(?:en/sv)/sg/en/si/sl/sk/sk/th/(?:en/th)/us/(?:en/es))//https://(?:www\.)?ikea\.(?:ae/at/be/bh/ca/ch/cl/co\.il/co\.jp/co\.nz/co\.th/co\.uk/com\.au/com\.co/com\.eg/com\.mx/com\.my/com\.sg/cz/de/dk/ee/eg/fi/fr/hr/hu/ie/in/it/jo/jp/kr/lt/lv/ma/mx/nl/no/om/ph/pl/pt/qa/ro/rs/sa/se/sg/si/sk/us)/(?:[a-z]{2}/){0,2})cat/[a-z0-9]+(?:-[a-z0-9]+)*/$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "continuation": null,
  "currency": "USD",
  "delivery_availability": null,
  "language": "en",
  "market": "US",
  "observed_at_ms": 1797262586660,
  "records": [
    {
      "article_number": null,
      "color": null,
      "currency": "USD",
      "depth": null,
      "description": null,
      "height": null,
      "name": "BILLY, Bookcase, white, 31 1/2x11x79 1/2 \"",
      "price": 79,
      "rating": 4.5,
      "review_count": 2170,
      "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
      "width": null
    }
  ],
  "source_url": "https://www.ikea.com/us/en/cat/bookcases-10382/",
  "store_stock": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `currency` | The three-letter ISO currency code associated with the localized category page. |
| `market` | The two-letter ISO country code representing the regional IKEA market. |
| `language` | The two-letter language code used by the localized category storefront. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the category page was fetched. |
| `records[].name` | Full product display name including the product line, type, color, and dimensions. |
| `records[].price` | Numeric retail price of the item in the localized market currency. |
| `records[].rating` | Average user review rating on a scale up to 5.0. |
| `records[].review_count` | Total count of submitted customer reviews for the product. |
| `records[].url` | Canonical product page URL for the specific item. |
| `complete` | Boolean flag indicating whether the entire category dataset was returned; defaults to false as only the first page is fetched. |

### Notes

- Category URLs must follow the format `.../cat/{category-name-id}/` with no query parameters or hash fragments.
- Results are limited to the initial page of category results; pagination parameters and sorting filters are not supported.
- Detailed product attributes like stock or materials are omitted, but product URLs can be resolved using [ikea/variants](/apis/ikea/variants) or [ikea/availability](/apis/ikea/availability).
- Data comes from IKEA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/discover.json`](../../../catalog/models/ikea/discover.json) · Store page: https://www.sandbase.ai/model/ikea/discover
