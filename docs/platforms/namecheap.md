# Namecheap API: 8 endpoints with pricing and code examples

Call 8 Namecheap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`namecheap/auction-detail`](../models/namecheap/auction-detail.md) | Inspect one auction or buy-now sale returned by search_auctions or auctions, or a pasted https://www.namecheap.com/market/{domain}/ URL;… | about $0.01 per call |
| [`namecheap/auctions`](../models/namecheap/auctions.md) | List currently running Namecheap Market auctions; optionally filter by TLD. | about $0.01 per call |
| [`namecheap/check-domains`](../models/namecheap/check-domains.md) | You already know the exact names to check. | about $0.01 per call |
| [`namecheap/market-overview`](../models/namecheap/market-overview.md) | Get per-collection match counts and a preview for a keyword, or the Market home without a keyword. | about $0.01 per call |
| [`namecheap/marketplace-listings`](../models/namecheap/marketplace-listings.md) | See which registered names on a keyword are for sale and at what asking price. | about $0.01 per call |
| [`namecheap/search-auctions`](../models/namecheap/search-auctions.md) | Find current expired-domain auctions or buy-now domains matching keywords (e.g. | about $0.01 per call |
| [`namecheap/search-domains`](../models/namecheap/search-domains.md) | Start here with a brand or keyword to see which extensions are free and what Namecheap displays for them. | about $0.01 per call |
| [`namecheap/tld-pricing`](../models/namecheap/tld-pricing.md) | Compare extension prices or look up renewal/transfer cost for a TLD. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/auction-detail", "id": "cthy.com"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
