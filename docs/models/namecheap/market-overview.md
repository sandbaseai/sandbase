# Namecheap Market Overview API: pricing, parameters and code examples

`namecheap/market-overview` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get per-collection match counts and a preview for a keyword, or the Market home without a keyword.

## Pricing

- **$0.01 per call** (USD)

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

The Namecheap Market home view for a keyword: every public collection (Popular auctions, Closeouts, AI, SEO Friendly, Buy Now, Completed Listings) with its match count and up to 15 top rows. One call to see where a keyword has inventory before paging with search_auctions.

### When to use

Get per-collection match counts and a preview for a keyword, or the Market home without a keyword.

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

### Notes

- Data comes from Namecheap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/market-overview.json`](../../../catalog/models/namecheap/market-overview.json) · Store page: https://www.sandbase.ai/model/namecheap/market-overview
