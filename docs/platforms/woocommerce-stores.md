# WooCommerce stores API: 1 endpoints with pricing and code examples

Call 1 WooCommerce stores endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`woocommerce/get-product`](../models/woocommerce/get-product.md) | Pull product descriptions, pricing, stock, images, and variations from WooCommerce stores using a product URL or store domain with an ID,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=woocommerce%2Fget-product#inspect) |

## Quick start

[Preview `woocommerce/get-product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=woocommerce%2Fget-product) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "woocommerce/get-product", "url": "https://woocommerce.com/products/woocommerce-subscriptions/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
