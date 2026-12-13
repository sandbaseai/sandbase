# Amazon Brazil Search API: pricing, parameters and code examples

`amazon-br/search` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating count, Prime badge, sponsored flag and product URL.

## Pricing

- **$0.01 per call** (USD)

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

Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating count, Prime badge, sponsored flag and product URL. Pages 1-20; blocked pages raise an error.

### When to use

Search Amazon.com.br by keyword and return one result page: ASIN, title, BRL price and list price, rating and rating count, Prime badge, sponsored flag and product URL. Pages 1-20; blocked pages raise an error.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "country": "BR",
  "has_more": true,
  "next_page": 2,
  "observed_at_ms": 1792380339360,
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
        "amount": 584.09,
        "currency": "BRL",
        "display": "R$ 584,09"
      },
      "prime": false,
      "rating": 4.8,
      "rating_count": 95186,
      "sponsored": false,
      "title": "Echo Dot (Geração mais recente) | Smart speaker com Alexa, som vibrante e potente, Wi-Fi e Bluetooth | Cor Preta, com Acesso Antecipado à Alexa+",
      "url": "https://www.amazon.com.br/dp/B09B8VGCR8"
    }
  ],
  "url": "https://www.amazon.com.br/s?k=echo+dot&page=1"
}
```

### Notes

- Data comes from Amazon Brazil through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/search.json`](../../../catalog/models/amazon-br/search.json) · Store page: https://www.sandbase.ai/model/amazon-br/search
