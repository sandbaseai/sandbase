# Amazon Brazil Review Summary API: pricing, parameters and code examples

`amazon-br/review-summary` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star histogram and the top reviews on the page (text, stars, date, verified buy).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/review-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/review-summary', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/review-summary", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/review-summary", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/amazon-br/review-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp\|gp/product)/[A-Za-z0-9]{10}(?:[/?#]\|$).  |
| `asin` | string |  | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$.  |

## Details

The Amazon Brazil Review Summary API returns public review metrics and featured customer reviews displayed on Amazon.com.br product pages. It provides overall rating stats, rating counts, star histograms, and the top visible reviews. Requests require either an ASIN identifier or a full Amazon.com.br product URL.

### Use cases

- Monitor average product ratings and overall review volume over time for specific ASINs on Amazon.com.br.
- Extract customer sentiment and recurring feedback themes from the top-ranked reviews on a product page.
- Verify whether the most prominent reviews represent verified purchases.
- Track review variations to see which specific product color or configuration reviewers purchased.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/review-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B09B8VGCR8"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B09B8VGCR8",
  "count": 8,
  "count_text": "(99.990)",
  "country": "BR",
  "coverage": "product_page_sample",
  "histogram": [],
  "observed_at_ms": 1797262592822,
  "rating": 4.8,
  "rating_count": 99990,
  "rating_text": "4,8 de 5 estrelas",
  "title": "Echo Dot Smart speaker com Alexa, som vibrante e potente, Wi-Fi e Bluetooth | Cor Preta, com Acesso Antecipado à Alexa+",
  "top_reviews": [
    {
      "author": "César Filho",
      "country": "Brasil",
      "date": "2026-12-09",
      "date_text": "Avaliado no Brasil em 9 de dezembro de 2026",
      "helpful_votes": 1,
      "id": "R2AOV17LOB8Z8S",
      "rating": 5,
      "text": "Simplesmente excelente! A qualidade do som surpreende pelo tamanho, a Alexa responde rapidamente aos comandos e facilita muito as tarefas do dia a dia. É prá...",
      "title": "Tecnologia, praticidade e ótima qualidade de som!",
      "url": "https://www.amazon.com.br/gp/customer-reviews/R2AOV17LOB8Z8S",
      "variation": [
        "Cor: Preto"
      ],
      "verified_purchase": true
    }
  ],
  "url": "https://www.amazon.com.br/dp/B09B8VGCR8"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `asin` | The 10-character Amazon Standard Identification Number or ISBN-10 of the product. |
| `rating` | The average customer rating out of 5 stars as a decimal number. |
| `rating_count` | The total number of customer ratings recorded for the product. |
| `coverage` | Indicates the scope of extracted data, showing 'product_page_sample' for reviews listed directly on the main product listing. |
| `top_reviews[].id` | The unique identifier for the customer review. |
| `top_reviews[].rating` | The star rating given by the reviewer as an integer from 1 to 5. |
| `top_reviews[].date` | The date when the review was published, formatted as YYYY-MM-DD. |
| `top_reviews[].helpful_votes` | The number of users who marked the review as helpful. |
| `top_reviews[].verified_purchase` | A boolean indicating whether Amazon confirmed the reviewer purchased the item on Amazon.com.br. |
| `top_reviews[].variation[]` | Product options selected by the reviewer, such as color or hardware configuration. |

### Notes

- Requests accept either a 10-character 'asin' or a full 'url' pointing to an Amazon.com.br product page under /dp/ or /gp/product/.
- This endpoint extracts only the top reviews present on the main product page sample; paginated review archives are not retrieved.
- For broader catalog information or listing details beyond reviews, query [amazon-br/product](/apis/amazon-br/product).
- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/review-summary.json`](../../../catalog/models/amazon-br/review-summary.json) · Store page: https://www.sandbase.ai/model/amazon-br/review-summary
