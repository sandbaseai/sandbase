# Namecheap Search Auctions API: pricing, parameters and code examples

`namecheap/search-auctions` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find current expired-domain auctions or buy-now domains matching keywords (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This endpoint searches Namecheap Market domain listings, including expired-domain auctions, closeouts, and buy-now inventory. It accepts keyword patterns, character composition rules, pricing ranges, bid minimums, and specific TLD lists to filter results. Use it when you need granular filtering over market listings rather than standard static feeds.

### Use cases

- Monitor ending auctions for short, numeric-only domains with existing bid activity.
- Filter buy-now domains containing specific brand or product keywords below a target USD price threshold.
- Track expired domains in specific TLDs like .com or .net that have no hyphens or numbers.
- Search curated domain collections such as closeouts or recent 90-day sales for valuation research.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of listing records returned in the current response page. |
| `next_continuation` | Opaque pagination token to supply in the subsequent request's continuation parameter. |
| `total_count` | The total number of domain listings matching the applied query filters. |
| `sales[].id` | The unique marketplace identifier string for the listing. |
| `sales[].domain` | The full domain name offered for sale, including the extension. |
| `sales[].bid_count` | The total number of bids submitted on an auction listing. |
| `sales[].end_date` | The ISO 8601 UTC timestamp indicating when the auction or listing closes. |
| `sales[].min_bid` | The minimum acceptable next bid amount in USD. |
| `sales[].price` | The current auction price or fixed buy-now price in USD. |
| `sales[].sale_type` | The sale model, such as 'auction' or 'buy_now'. |

### Notes

- Pagination uses opaque string tokens via `next_continuation` passed into the `continuation` request field, with page sizes capped at 100 rows.
- Keywords support comma-separated values for OR logic, matching prefixes and substrings across domain names.
- For quick access to an unfiltered, fixed 30-row auction feed without query parameters, use [namecheap/auctions](/apis/namecheap/auctions).
- To inspect full listing details, bid histories, or seller information for an individual auction, pass `sales[].id` to [namecheap/auction-detail](/apis/namecheap/auction-detail).
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/search-auctions.json`](../../../catalog/models/namecheap/search-auctions.json) · Store page: https://www.sandbase.ai/model/namecheap/search-auctions
