# Affiliate.com API: 9 endpoints with pricing and code examples

Call 9 Affiliate.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`affiliate/identifiers-asin-to-barcode`](../models/affiliate/identifiers-asin-to-barcode.md) | Find the UPC/EAN barcodes behind Amazon ASINs, to match an Amazon listing to other retailers. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fidentifiers-asin-to-barcode#inspect) |
| [`affiliate/identifiers-barcode-to-asin`](../models/affiliate/identifiers-barcode-to-asin.md) | Find the Amazon ASINs, and the marketplaces they are listed in, for a product barcode. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fidentifiers-barcode-to-asin#inspect) |
| [`affiliate/identifiers-url-to-barcode`](../models/affiliate/identifiers-url-to-barcode.md) | Turn a retailer product page URL into its UPC/EAN barcodes, to look the same product up elsewhere. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fidentifiers-url-to-barcode#inspect) |
| [`affiliate/merchants-get`](../models/affiliate/merchants-get.md) | Read one merchant's full profile, network, canonical record and link templates by an ID from merchants/search. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fmerchants-get#inspect) |
| [`affiliate/merchants-search`](../models/affiliate/merchants-search.md) | Find retailers and brands across affiliate networks by name or domain, and see which network carries them, how many products they list,… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fmerchants-search#inspect) |
| [`affiliate/networks-get`](../models/affiliate/networks-get.md) | Read one affiliate network's merchant count, active merchants, product count and countries by its ID. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fnetworks-get#inspect) |
| [`affiliate/networks-groups`](../models/affiliate/networks-groups.md) | List the affiliate platform brands Affiliate.com aggregates, before narrowing to their regional networks. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fnetworks-groups#inspect) |
| [`affiliate/networks-list`](../models/affiliate/networks-list.md) | Find which affiliate networks (Impact, Awin, Rakuten, CJ and their regional instances) Affiliate.com indexes, with merchant and product… | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fnetworks-list#inspect) |
| [`affiliate/products-search`](../models/affiliate/products-search.md) | Search affiliate product listings by keyword, identifier, price, brand, merchant or network. | [variable (reference: $0.05)](https://sandbaseai.github.io/cli/?model=affiliate%2Fproducts-search#inspect) |

## Quick start

[Preview `affiliate/identifiers-asin-to-barcode` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=affiliate%2Fidentifiers-asin-to-barcode) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "affiliate/identifiers-asin-to-barcode", "asins": ["B0C792QRW6", "B00AQUO5RI"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
