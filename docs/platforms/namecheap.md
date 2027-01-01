# Namecheap API: 8 endpoints with pricing and code examples

Call 8 Namecheap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`namecheap/auction-detail`](../models/namecheap/auction-detail.md) | Inspect one auction or buy-now sale returned by search_auctions or auctions, or a pasted https://www.namecheap.com/market/{domain}/ URL;… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fauction-detail#inspect) |
| [`namecheap/auctions`](../models/namecheap/auctions.md) | List currently running Namecheap Market auctions; optionally filter by TLD. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fauctions#inspect) |
| [`namecheap/check-domains`](../models/namecheap/check-domains.md) | You already know the exact names to check. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fcheck-domains#inspect) |
| [`namecheap/market-overview`](../models/namecheap/market-overview.md) | Get per-collection match counts and a preview for a keyword, or the Market home without a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fmarket-overview#inspect) |
| [`namecheap/marketplace-listings`](../models/namecheap/marketplace-listings.md) | See which registered names on a keyword are for sale and at what asking price. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fmarketplace-listings#inspect) |
| [`namecheap/search-auctions`](../models/namecheap/search-auctions.md) | Search Namecheap domain auction and buy-now listings by keyword patterns, character rules, price limits, bid counts, and specific TLD… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fsearch-auctions#inspect) |
| [`namecheap/search-domains`](../models/namecheap/search-domains.md) | Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Fsearch-domains#inspect) |
| [`namecheap/tld-pricing`](../models/namecheap/tld-pricing.md) | Compare extension prices or look up renewal/transfer cost for a TLD. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=namecheap%2Ftld-pricing#inspect) |

## Quick start

[Preview `namecheap/auction-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=namecheap%2Fauction-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/auction-detail", "id": "cthy.com"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
