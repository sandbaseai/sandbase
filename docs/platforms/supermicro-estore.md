# Supermicro eStore API: 4 endpoints with pricing and code examples

Call 4 Supermicro eStore endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`store-supermicro/configurator-options`](../models/store-supermicro/configurator-options.md) | Before price_configuration: which CPUs, DIMMs, drives and NICs fit a system, and what the default build costs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=store-supermicro%2Fconfigurator-options#inspect) |
| [`store-supermicro/price-configuration`](../models/store-supermicro/price-configuration.md) | "How much is SYS-112H-TN with a Xeon 6515P, 8x 64GB and two 3.84TB NVMe drives?" Take SKUs from configurator_options. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=store-supermicro%2Fprice-configuration#inspect) |
| [`store-supermicro/product`](../models/store-supermicro/product.md) | Details and base price for a known SKU or store.supermicro.com/us_en/<product>.html URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=store-supermicro%2Fproduct#inspect) |
| [`store-supermicro/search-products`](../models/store-supermicro/search-products.md) | Find Supermicro systems or parts by model, CPU platform or keyword ("epyc", "SYS-112H-TN", "4U GPU"). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=store-supermicro%2Fsearch-products#inspect) |

## Quick start

[Preview `store-supermicro/configurator-options` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=store-supermicro%2Fconfigurator-options) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "store-supermicro/configurator-options", "sku": "SYS-112H-TN"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
