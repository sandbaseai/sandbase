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

Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star histogram and the top reviews on the page (text, stars, date, verified buy). Paginated review lists need sign-in and are not read.

### When to use

Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star histogram and the top reviews on the page (text, stars, date, verified buy). Paginated review lists need sign-in and are not read.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/review-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B09B8VGCR8",
  "count": 8,
  "count_text": "(95.186)",
  "country": "BR",
  "coverage": "product_page_sample",
  "histogram": [
    {
      "percent": 90,
      "stars": 5
    }
  ],
  "observed_at_ms": 1792380348130,
  "rating": 4.8,
  "rating_count": 95186,
  "rating_text": "4,8 de 5 estrelas",
  "title": "Echo Dot (Geração mais recente) | Smart speaker com Alexa, som vibrante e potente, Wi-Fi e Bluetooth | Cor Preta, com Acesso Antecipado à Alexa+",
  "top_reviews": [
    {
      "author": "Diele",
      "country": "Brasil",
      "date": "2026-10-18",
      "date_text": "Avaliado no Brasil em 18 de outubro de 2026",
      "helpful_votes": null,
      "id": "RY3CITMXG9A1L",
      "rating": 5,
      "text": "Estou gostando, entrega super rápida prevista para dia 29/10 chegou dia 17/10. Ela tem um som muito gostoso de ouvir to bem apaixonada até o momento, não con...",
      "title": "Perfeitinha",
      "url": "https://www.amazon.com.br/gp/customer-reviews/RY3CITMXG9A1L",
      "variation": [
        "Cor: Preto"
      ],
      "verified_purchase": true
    }
  ],
  "url": "https://www.amazon.com.br/dp/B09B8VGCR8"
}
```

### Notes

- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/review-summary.json`](../../../catalog/models/amazon-br/review-summary.json) · Store page: https://www.sandbase.ai/model/amazon-br/review-summary
