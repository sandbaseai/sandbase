# Amazon Brazil Product API: pricing, parameters and code examples

`amazon-br/product` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box seller and shipper ('Vendido por' / 'Enviado por'), rating summary, images, feature bullets,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/amazon-br/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp\|gp/product)/[A-Za-z0-9]{10}(?:[/?#]\|$).  |
| `asin` | string |  | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$.  |

## Details

Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box seller and shipper ('Vendido por' / 'Enviado por'), rating summary, images, feature bullets, specifications and variations.

### When to use

Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box seller and shipper ('Vendido por' / 'Enviado por'), rating summary, images, feature bullets, specifications and variations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/product" \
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
  "availability_text": "Em estoque",
  "brand": "Amazon",
  "byline": "Marca: Amazon",
  "country": "BR",
  "features": [
    "SOM VIBRANTE E POTENTE - Experimente um áudio aprimorado — vocais mais nítidos, graves mais potentes — para uma experiência Echo Dot ainda mais imersiva."
  ],
  "fulfilled_by_amazon": true,
  "in_stock": true,
  "list_price": {
    "amount": null,
    "currency": null,
    "display": null
  },
  "observed_at_ms": 1792380341074,
  "photos": [
    {
      "thumbnail_url": "https://m.media-amazon.com/images/I/41FmyNu2sAL._AC_US40_.jpg",
      "url": "https://m.media-amazon.com/images/I/61evEYmxBZL._AC_SL1000_.jpg"
    }
  ],
  "price": {
    "amount": 584.09,
    "currency": "BRL",
    "display": "R$ 584,09"
  },
  "review_summary": {
    "count_text": "(95.186)",
    "rating": 4.8,
    "rating_count": 95186,
    "rating_text": "4,8 de 5 estrelas"
  },
  "savings_percent": null,
  "seller": "Amazon.com.br",
  "seller_id": null,
  "ships_from": "Amazon.com.br",
  "sold_by_amazon": true,
  "specifications": [
    {
      "name": "Tamanho",
      "value": "100 mm x 100 mm x 89 mm"
    }
  ],
  "title": "Echo Dot (Geração mais recente) | Smart speaker com Alexa, som vibrante e potente, Wi-Fi e Bluetooth | Cor Preta, com Acesso Antecipado à Alexa+",
  "url": "https://www.amazon.com.br/dp/B09B8VGCR8",
  "variations": {
    "dimensions": [
      {
        "key": "color_name",
        "label": "Cor",
        "values": [
          "Azul"
        ]
      }
    ],
    "variants": [
      {
        "asin": "B09B8VGCR8",
        "attributes": {
          "color_name": "Preto",
          "configuration": "Echo Dot"
        },
        "selected": true,
        "url": "https://www.amazon.com.br/dp/B09B8VGCR8"
      }
    ]
  }
}
```

### Notes

- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/product.json`](../../../catalog/models/amazon-br/product.json) · Store page: https://www.sandbase.ai/model/amazon-br/product
