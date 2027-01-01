# Tiendanube / Nuvemshop stores API: 1 endpoints with pricing and code examples

Call 1 Tiendanube / Nuvemshop stores endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tiendanube/get-product`](../models/tiendanube/get-product.md) | Pull product details, pricing, variant inventory, SKUs, and images from Tiendanube or Nuvemshop stores using a product page URL or store… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tiendanube%2Fget-product#inspect) |

## Quick start

[Preview `tiendanube/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tiendanube%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiendanube/get-product", "url": "https://tienda.juguetesrasti.com.ar/productos/bimbi-5-cubos-apilables/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
