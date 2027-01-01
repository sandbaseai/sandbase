# MercadoCar Brazil API: 2 endpoints with pricing and code examples

Call 2 MercadoCar Brazil endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mercadocar-com-br/get-product`](../models/mercadocar-com-br/get-product.md) | Retrieving manufacturer, part number (MPN), BRL price, installment options, stock availability, vehicle compatibility, and categories for… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=mercadocar-com-br%2Fget-product#inspect) |
| [`mercadocar-com-br/search-products`](../models/mercadocar-com-br/search-products.md) | Finding auto parts, filters, brakes, and accessories on mercadocar.com.br with BRL prices and product links. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=mercadocar-com-br%2Fsearch-products#inspect) |

## Quick start

[Preview `mercadocar-com-br/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mercadocar-com-br%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mercadocar-com-br/get-product", "slug": "filtro-rotattivo-daf-cf85xf105-wega-motors-wor5001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
