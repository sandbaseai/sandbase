# Amazon Brazil Offer API: pricing, parameters and code examples

`amazon-br/offer` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock state and text, seller and shipper, delivery promise and the other-offers summary.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/offer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/offer', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/offer", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/offer", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/amazon-br/offer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp\|gp/product)/[A-Za-z0-9]{10}(?:[/?#]\|$).  |
| `asin` | string |  | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$.  |
| `include_other_offers` | boolean |  | Also fetch the first page (up to 10) of other sellers' offers. One extra request.  |

## Details

Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock state and text, seller and shipper, delivery promise and the other-offers summary. Set include_other_offers to also read the first page of other sellers' offers from the public all-offers drawer.

### When to use

Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock state and text, seller and shipper, delivery promise and the other-offers summary. Set include_other_offers to also read the first page of other sellers' offers from the public all-offers drawer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/offer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `include_other_offers` | boolean | No | Also fetch the first page (up to 10) of other sellers' offers. One extra request. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "8550801488",
  "availability_text": "Em estoque",
  "country": "BR",
  "delivery_date_text": "Sexta-feira, 23 de Outubro",
  "delivery_price_text": "GRÁTIS",
  "delivery_text": "Entrega GRÁTIS Sexta-feira, 23 de Outubro no seu primeiro pedido",
  "fulfilled_by_amazon": true,
  "in_stock": true,
  "list_price": {
    "amount": 79.9,
    "currency": "BRL",
    "display": "R$ 79,90"
  },
  "observed_at_ms": 1792380346525,
  "offer_state": "featured_offer",
  "other_offers": {
    "count": 10,
    "offers": [
      {
        "condition": "Usado - Bom",
        "delivery_text": "Entrega GRÁTIS Sexta-feira, 23 de Outubro. Se pedir dentro de 6 hrs 34 mins.",
        "fulfilled_by_amazon": true,
        "price": {
          "amount": 39.5,
          "currency": "BRL",
          "display": "R$ 39,50"
        },
        "seller": "Estação Cultural Americana",
        "seller_id": "A2PWREFGX3TU7P",
        "ships_from": "Amazon",
        "sold_by_amazon": false
      }
    ],
    "total_count": 130
  },
  "other_offers_text": "Comparar outras 131 ofertas a partir de R$39,50 Entrega GRÁTIS.",
  "price": {
    "amount": 44.18,
    "currency": "BRL",
    "display": "R$ 44,18"
  },
  "savings_percent": null,
  "secondary_delivery_text": null,
  "seller": "Amazon.com.br",
  "seller_id": null,
  "ships_from": "Amazon.com.br",
  "sold_by_amazon": true,
  "title": "Pai rico, pai pobre: Edição de 20 anos atualizada e ampliada",
  "url": "https://www.amazon.com.br/dp/8550801488"
}
```

### Notes

- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/offer.json`](../../../catalog/models/amazon-br/offer.json) · Store page: https://www.sandbase.ai/model/amazon-br/offer
