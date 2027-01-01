# Microsoft Azure API: 6 endpoints with pricing and code examples

Call 6 Microsoft Azure endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`azure-microsoft/get-avd-pricing`](../models/azure-microsoft/get-avd-pricing.md) | Azure Virtual Desktop per-user licence and service-fee prices in a region. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azure-microsoft%2Fget-avd-pricing#inspect) |
| [`azure-microsoft/get-vm-sku`](../models/azure-microsoft/get-vm-sku.md) | Compare one VM size across regions, or get the full attribute and price set for an offer_id returned by list_vm_prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azure-microsoft%2Fget-vm-sku#inspect) |
| [`azure-microsoft/list-regions`](../models/azure-microsoft/list-regions.md) | First call: find the `region` slug (for list_vm_prices, get_vm_sku, get_avd_pricing) or the `arm_region_name` (for search_retail_prices)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azure-microsoft%2Flist-regions#inspect) |
| [`azure-microsoft/list-services`](../models/azure-microsoft/list-services.md) | Discover which Azure service a pricing question is about and its pricing page URL; the slug is the calculator's service identifier. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azure-microsoft%2Flist-services#inspect) |
| [`azure-microsoft/list-vm-prices`](../models/azure-microsoft/list-vm-prices.md) | Get Azure virtual machine retail list prices joined with core counts and RAM by region, operating system, compute series, and workload… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azure-microsoft%2Flist-vm-prices#inspect) |
| [`azure-microsoft/search-retail-prices`](../models/azure-microsoft/search-retail-prices.md) | Official meter-level prices, meter ids, reservation and savings plan rates, or non-USD list prices (currency_code). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=azure-microsoft%2Fsearch-retail-prices#inspect) |

## Quick start

[Preview `azure-microsoft/get-avd-pricing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=azure-microsoft%2Fget-avd-pricing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "azure-microsoft/get-avd-pricing", "region": "europe-west"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
