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

The Amazon Brazil Offer API returns real-time featured buy-box pricing, stock availability, seller details, and shipping promises for a given product on Amazon.com.br. It accepts either an ASIN or a direct Amazon Brazil product URL as input. It can also optionally retrieve the first page of additional merchant offers.

### Use cases

- Monitor featured offer prices and list discounts on Amazon.com.br.
- Track buy-box ownership between first-party Amazon and third-party marketplace sellers.
- Check real-time Brazilian stock status and fulfillment availability for catalog inventory.
- Compare delivery estimates and shipping costs across selected product listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/offer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B09B8VGCR8"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `include_other_offers` | boolean | No | Also fetch the first page (up to 10) of other sellers' offers. One extra request. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B09B8VGCR8",
  "availability_text": "Em estoque",
  "country": "BR",
  "delivery_date_text": "Hoje",
  "delivery_price_text": "GRÁTIS",
  "delivery_text": "Entrega GRÁTIS Hoje no seu primeiro pedido. Se pedir dentro de 4 hrs 8 mins",
  "fulfilled_by_amazon": true,
  "in_stock": true,
  "list_price": {
    "amount": 649,
    "currency": "BRL",
    "display": "R$ 649,00"
  },
  "observed_at_ms": 1797262591196,
  "offer_state": "featured_offer",
  "other_offers": null,
  "other_offers_text": null,
  "price": {
    "amount": 389,
    "currency": "BRL",
    "display": "R$ 389,00"
  },
  "savings_percent": 40,
  "secondary_delivery_text": null,
  "seller": "Amazon.com.br",
  "seller_id": null,
  "ships_from": "Amazon.com.br",
  "sold_by_amazon": true,
  "title": "Echo Dot Smart speaker com Alexa, som vibrante e potente, Wi-Fi e Bluetooth | Cor Preta, com Acesso Antecipado à Alexa+",
  "url": "https://www.amazon.com.br/dp/B09B8VGCR8"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `asin` | The 10-character Amazon Standard Identification Number identifying the product. |
| `in_stock` | Boolean indicator showing whether the featured offer is currently in stock. |
| `availability_text` | Raw localized inventory status string as displayed on the product page, such as 'Em estoque'. |
| `price.amount` | Current selling price as a numeric value in BRL. |
| `price.currency` | Three-letter ISO currency code for the price, which is BRL. |
| `list_price.amount` | Original reference or list price as a numeric value before any discount. |
| `savings_percent` | Calculated discount percentage relative to the list price. |
| `seller` | Display name of the merchant selling the featured offer, or 'Amazon.com.br' for direct sales. |
| `fulfilled_by_amazon` | Boolean indicating whether the order is packed and dispatched directly by Amazon. |
| `delivery_text` | Full localized delivery promise string, including cutoff times and shipping cost indicators. |

### Notes

- Requests require either a 10-character string in `asin` or a valid Amazon.com.br product URL in `url`.
- Setting `include_other_offers` to true retrieves up to 10 alternative seller listings from the first page of the public offers drawer.
- For broader product catalog metadata and full specifications, use [amazon-br/product](/apis/amazon-br/product), or search for items using [amazon-br/search](/apis/amazon-br/search).
- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/offer.json`](../../../catalog/models/amazon-br/offer.json) · Store page: https://www.sandbase.ai/model/amazon-br/offer
