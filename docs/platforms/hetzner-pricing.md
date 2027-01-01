# Hetzner pricing API: 5 endpoints with pricing and code examples

Call 5 Hetzner pricing endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hetzner/cloud-servers`](../models/hetzner/cloud-servers.md) | Compare Hetzner Cloud VM prices across locations or find the cheapest type with a given vCPU count. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hetzner%2Fcloud-servers#inspect) |
| [`hetzner/dedicated-servers`](../models/hetzner/dedicated-servers.md) | Compare dedicated bare-metal servers or find the product key for a model before calling dedicated_server or product_price. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hetzner%2Fdedicated-servers#inspect) |
| [`hetzner/product-price`](../models/hetzner/product-price.md) | Price a product key returned by dedicated_servers, or any ROBOT_/CLOUD_ id seen on hetzner.com. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hetzner%2Fproduct-price#inspect) |
| [`hetzner/server-auction`](../models/hetzner/server-auction.md) | Find available servers in the Hetzner Server Auction by CPU, RAM, and datacenter to return hardware specs, pricing, and scheduled price… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hetzner%2Fserver-auction#inspect) |
| [`hetzner/tax-rates`](../models/hetzner/tax-rates.md) | Turn a net Hetzner price into the gross price for a customer country. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hetzner%2Ftax-rates#inspect) |

## Quick start

[Preview `hetzner/cloud-servers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hetzner%2Fcloud-servers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hetzner/cloud-servers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
