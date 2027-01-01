# Azure Retail Prices API: 3 endpoints with pricing and code examples

Call 3 Azure Retail Prices endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`prices-azure/get-meter`](../models/prices-azure/get-meter.md) | When you have a `meter_id` (from search_prices, get_sku_prices, an Azure invoice or a cost export) and want its list price and the SKUs it… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prices-azure%2Fget-meter#inspect) |
| [`prices-azure/get-sku-prices`](../models/prices-azure/get-sku-prices.md) | When you know the ARM SKU (`Standard_D2s_v3`, `Premium_SSD_Managed_Disks_P30`) and the region; take `arm_sku_name` values from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prices-azure%2Fget-sku-prices#inspect) |
| [`prices-azure/search-prices`](../models/prices-azure/search-prices.md) | Start here for any 'what does X cost on Azure in region Y' question: Synapse dedicated SQL pool DWUs, virtual machine sizes, managed… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=prices-azure%2Fsearch-prices#inspect) |

## Quick start

[Preview `prices-azure/get-meter` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=prices-azure%2Fget-meter) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "prices-azure/get-meter", "meter_id": "ae331802-83a5-4b9e-b287-85675f794e3d"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
