# Namecheap Market Overview API: pricing, parameters and code examples

`namecheap/market-overview` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get per-collection match counts and a preview for a keyword, or the Market home without a keyword.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/market-overview"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/market-overview', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/market-overview", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/market-overview", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/namecheap/market-overview` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keywords` | string |  | Search terms matched against the domain name (prefix/substring, as the Market search box does). Comma-separated terms are OR-combined: `gun,rifle,shooting`. Pattern: ^[A-Za-z0-9,. -]+$.  |

## Details

This API retrieves an overview of public Namecheap Market collections, including Popular auctions, Closeouts, AI, and other categories. It returns total domain counts alongside a preview of up to 15 top listings per collection. An optional keyword parameter can be supplied to filter results across all collections before running detailed paginated searches.

### Use cases

- Checking which market collections contain domain inventory matching a target keyword.
- Displaying a dashboard overview of trending and top-bidded auctions across Namecheap.
- Monitoring overall listing volume across major TLD categories such as .ai or .com.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/market-overview" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keywords` | string | No | Search terms matched against the domain name (prefix/substring, as the Market search box does). Comma-separated terms are OR-combined: `gun,rifle,shooting`. Pattern: ^[A-Za-z0-9,. -]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collections": [
    {
      "count": 15,
      "heading": "Popular",
      "id": "dYsn8hEq5HbUdPNtShU3xC",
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
      "slug": "auctions",
      "subheading": "Explore our most active auctions",
      "total_count": 1324358,
      "url": "https://www.namecheap.com/market/auctions/"
    }
  ],
  "observed_at_ms": 1797167839976,
  "query": null,
  "source_url": "https://www.namecheap.com/market/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `collections[].heading` | Display name of the collection, such as 'Popular', 'Closeouts', or 'AI'. |
| `collections[].slug` | URL segment identifier for the collection category. |
| `collections[].total_count` | Total number of domain listings matching the query in this collection. |
| `collections[].count` | Number of preview listings returned in the sales array, up to 15. |
| `collections[].sales[].domain` | The fully qualified domain name listed for sale. |
| `collections[].sales[].min_bid` | Minimum allowed amount for the next bid in whole currency units. |
| `collections[].sales[].bid_count` | Total count of bids placed on the auction listing. |
| `collections[].sales[].end_date` | ISO 8601 UTC timestamp indicating when the auction listing closes. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the market data was retrieved. |

### Notes

- The keywords parameter accepts comma-separated values (combining them as OR) matching the regex pattern ^[A-Za-z0-9,. -]+$.
- Each collection returns a maximum preview of 15 listings; use [namecheap/search-auctions](/apis/namecheap/search-auctions) to retrieve paginated results for a specific search.
- Sending an empty request body returns default market collections without keyword filtering.
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/market-overview.json`](../../../catalog/models/namecheap/market-overview.json) · Store page: https://www.sandbase.ai/model/namecheap/market-overview
