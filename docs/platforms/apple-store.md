# Apple Store API: 7 endpoints with pricing and code examples

Call 7 Apple Store endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`apple/mac-configuration-price`](../models/apple/mac-configuration-price.md) | Get total prices, upgrade deltas, and retail part numbers for custom Mac builds by storefront code, collection ID, and optional hardware… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Fmac-configuration-price#inspect) |
| [`apple/mac-configurations`](../models/apple/mac-configurations.md) | First call for any Mac pricing question: discover the collection id, chip keys or core-count keys and dimension values for a storefront,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Fmac-configurations#inspect) |
| [`apple/product-availability`](../models/apple/product-availability.md) | Answering 'is the iPhone Duo in stock near 94030', 'where can I pick up a MacBook Air today', or 'when would it arrive' for the US Apple… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Fproduct-availability#inspect) |
| [`apple/product-search`](../models/apple/product-search.md) | Going from a product name to the part numbers product_availability takes, or listing the configurations of a current Apple product in the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Fproduct-search#inspect) |
| [`apple/refurbished-listing`](../models/apple/refurbished-listing.md) | List certified refurbished Apple inventory by storefront and line of business. Retrieve available models, specs, shipping turnaround, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Frefurbished-listing#inspect) |
| [`apple/retail-stores`](../models/apple/retail-stores.md) | Listing Apple stores in a country or resolving a store number / slug seen in pickup availability to its address and page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Fretail-stores#inspect) |
| [`apple/store-pickup-availability`](../models/apple/store-pickup-availability.md) | Checking where a stocked Apple product can be picked up. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=apple%2Fstore-pickup-availability#inspect) |

## Quick start

[Preview `apple/mac-configuration-price` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=apple%2Fmac-configuration-price) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "apple/mac-configuration-price", "collection": "MAC_MINI_2026_COLLECTION", "storefront": "tw"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
