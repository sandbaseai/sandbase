# Namecheap Auction Detail API: pricing, parameters and code examples

`namecheap/auction-detail` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Inspect one auction or buy-now sale returned by search_auctions or auctions, or a pasted https://www.namecheap.com/market/{domain}/ URL; `registered_date` tells whether a Market name was previously registered.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/auction-detail", "id": "cthy.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/auction-detail', {'id': 'cthy.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/auction-detail", {
  "id": "cthy.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/auction-detail", sandbase.Params{
	"id": "cthy.com",
})
```

Same call via the path form: `POST /v1/api/namecheap/auction-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | A domain in Market inventory (`cthy.com`), a Market sale id (`sTUPBW8FT7crRv2tGTtzV6`) or a Market sale URL.  |
| `bid_limit` | number |  | How many of the most recent bids to return.  |

## Details

One Namecheap Market sale by domain name, sale id or Market URL: price, minimum bid, bid and bidder counts, end date, renewal price, the domain's prior registration date and third-party metrics (Estibot and GoDaddy values, backlinks, Ahrefs/Semrush/Majestic scores), plus the recent bid history without bidder identities.

### When to use

Inspect one auction or buy-now sale returned by search_auctions or auctions, or a pasted https://www.namecheap.com/market/{domain}/ URL; `registered_date` tells whether a Market name was previously registered.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/auction-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "cthy.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bid_limit` | number | No | How many of the most recent bids to return. |
| `id` | string | Yes | A domain in Market inventory (`cthy.com`), a Market sale id (`sTUPBW8FT7crRv2tGTtzV6`) or a Market sale URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ahrefs_domain_rating": 43,
  "backlinks_count": 933,
  "bid_count": 113,
  "bidder_count": 21,
  "bids": [
    {
      "amount": 775.03,
      "bidder_level": 200,
      "bidder_win_count": 1,
      "created_date": "2026-11-05T16:14:49.000Z",
      "index": 113,
      "is_leading_bid": true,
      "is_proxy": true,
      "status": "processed"
    }
  ],
  "bids_returned": 12,
  "comment_count": 0,
  "domain": "cthy.com",
  "end_date": "2026-11-05T16:25:00.000Z",
  "end_date_extended_seconds": 1500,
  "estibot_value": 14000,
  "extensions_taken": 0,
  "godaddy_value": 5727,
  "id": "sTUPBW8FT7crRv2tGTtzV6",
  "inventory": null,
  "is_partner_sale": true,
  "is_premium_renewal": false,
  "keyword_search_count": 30,
  "keyword_search_query": "cthy",
  "majestic_citation_flow": null,
  "majestic_referring_domains": null,
  "majestic_trust_flow": null,
  "min_bid": 785.03,
  "monthly_visitors": null,
  "observed_at_ms": 1797167839814,
  "price": 775.03,
  "registered_date": "2003-09-28T00:00:00.000Z",
  "renew_price": 19.98,
  "sale_type": "auction",
  "semrush_authority_score": 5,
  "semrush_backlinks": 8498,
  "sold_price": 0,
  "sold_year": null,
  "status": "sold",
  "tld": "com",
  "updated_date": "2026-11-05T19:47:55.000Z",
  "url": "https://www.namecheap.com/market/cthy.com/"
}
```

### Notes

- Data comes from Namecheap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/auction-detail.json`](../../../catalog/models/namecheap/auction-detail.json) · Store page: https://www.sandbase.ai/model/namecheap/auction-detail
