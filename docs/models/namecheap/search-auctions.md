# Namecheap Search Auctions API: pricing, parameters and code examples

`namecheap/search-auctions` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find current expired-domain auctions or buy-now domains matching keywords (e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/search-auctions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/search-auctions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/search-auctions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/search-auctions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/namecheap/search-auctions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort column; the gateway's default order (relevance / ending soon) when omitted.  |
| `tlds` | array |  | Keep only these extensions, e.g. ["com","net"].  |
| `limit` | number |  | Rows per page (the gateway stops counting above 100).  |
| `keywords` | string |  | Search terms matched against the domain name (prefix/substring, as the Market search box does). Comma-separated terms are OR-combined: `gun,rifle,shooting`. Pattern: ^[A-Za-z0-9,. -]+$.  |
| `min_bids` | number |  | Only sales with at least this many bids (auctions).  |
| `direction` | string |  | Sort direction; needs `sort`.  |
| `price_max` | number |  | Maximum current price in USD.  |
| `price_min` | number |  | Minimum current price in USD.  |
| `sale_type` | string |  | `auction`: running auctions and closeouts (bids, end dates). `buy_now`: fixed-price inventory. Not combined with `collection`.  |
| `collection` | string |  | Search inside one Market collection instead: `closeout` (reduced-price auctions), `ai`, `seo-friendly`, `buynow`, `recent` (completed listings of the last 90 days).  |
| `no_hyphens` | boolean |  | Exclude names containing hyphens.  |
| `no_numbers` | boolean |  | Exclude names containing digits.  |
| `continuation` | string |  | Opaque cursor from a previous page's `next_continuation`. Pattern: ^[0-9]{1,5}$.  |
| `only_numbers` | boolean |  | Only all-numeric names.  |
| `name_length_max` | number |  | Name length max.  |
| `name_length_min` | number |  | Minimum length of the name without the extension.  |

## Details

Keyword-filtered search over Namecheap Market sales: the expired-domain auctions and closeouts (SaleTable), the buy-now inventory including Afternic and Sedo partner listings (BuyNowTable), or one named collection (CollectionTable). Filters by TLD, price, name length, bid count and character class; sort by end date, price or bid count; 100 rows per page with a continuation.

### When to use

Find current expired-domain auctions or buy-now domains matching keywords (e.g. `ammo`), optionally restricted by TLD, price or bids. Use `auctions` only for the fixed 30-row widget feed; use this for anything with a filter.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/search-auctions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `collection` | string | No | Search inside one Market collection instead: `closeout` (reduced-price auctions), `ai`, `seo-friendly`, `buynow`, `recent` (completed listings of the last 90 days). |
| `continuation` | string | No | Opaque cursor from a previous page's `next_continuation`. Pattern: ^[0-9]{1,5}$. |
| `direction` | string | No | Sort direction; needs `sort`. |
| `keywords` | string | No | Search terms matched against the domain name (prefix/substring, as the Market search box does). Comma-separated terms are OR-combined: `gun,rifle,shooting`. Pattern: ^[A-Za-z0-9,. -]+$. |
| `limit` | number | No | Rows per page (the gateway stops counting above 100). |
| `min_bids` | number | No | Only sales with at least this many bids (auctions). |
| `name_length_max` | number | No | Name length max. |
| `name_length_min` | number | No | Minimum length of the name without the extension. |
| `no_hyphens` | boolean | No | Exclude names containing hyphens. |
| `no_numbers` | boolean | No | Exclude names containing digits. |
| `only_numbers` | boolean | No | Only all-numeric names. |
| `price_max` | number | No | Maximum current price in USD. |
| `price_min` | number | No | Minimum current price in USD. |
| `sale_type` | string | No | `auction`: running auctions and closeouts (bids, end dates). `buy_now`: fixed-price inventory. Not combined with `collection`. |
| `sort` | string | No | Sort column; the gateway's default order (relevance / ending soon) when omitted. |
| `tlds` | array<string> | No | Keep only these extensions, e.g. ["com","net"]. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collection": null,
  "count": 100,
  "next_continuation": "2",
  "observed_at_ms": 1797167841816,
  "page": 1,
  "page_size": 100,
  "sales": [
    {
      "bid_count": 47,
      "domain": "tryagents.com",
      "end_date": "2026-12-17T15:00:00.000Z",
      "id": "6SQZgwVWBi4m7xVLXvJqVm",
      "inventory": null,
      "min_bid": 1161,
      "price": 1136,
      "sale_type": "auction",
      "status": "active",
      "tld": "com",
      "url": "https://www.namecheap.com/market/tryagents.com/"
    }
  ],
  "source_url": "https://www.namecheap.com/market/auctions/",
  "total_count": 1353210,
  "total_is_estimated": false
}
```

### Notes

- Data comes from Namecheap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/search-auctions.json`](../../../catalog/models/namecheap/search-auctions.json) · Store page: https://www.sandbase.ai/model/namecheap/search-auctions
