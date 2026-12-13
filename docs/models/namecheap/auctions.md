# Namecheap Auctions API: pricing, parameters and code examples

`namecheap/auctions` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List currently running Namecheap Market auctions; optionally filter by TLD.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "namecheap/auctions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('namecheap/auctions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("namecheap/auctions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "namecheap/auctions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/namecheap/auctions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tld` | string |  | Keep only auctions on this TLD. Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{0,62})(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,62}))?$.  |
| `limit` | number |  | Limit.  |

## Details

The expired-domain auction feed namecheap.com's domain search shows (Namecheap Market): current price, minimum bid, bid count, end date, renewal price and third-party value estimates.

### When to use

List currently running Namecheap Market auctions; optionally filter by TLD.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/namecheap/auctions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `tld` | string | No | Keep only auctions on this TLD. Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{0,62})(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,62}))?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "auctions": [
    {
      "ahrefs_domain_rating": null,
      "auction_type": "expired",
      "backlinks_count": 974,
      "bid_count": 47,
      "created_date": "2026-12-02T16:29:06.000Z",
      "domain": "tryagents.com",
      "end_date": "2026-12-17T15:00:00.000Z",
      "end_date_extended_ms": 0,
      "estibot_value": 0,
      "extensions_taken": 1,
      "godaddy_value": 1572,
      "id": "6SQZgwVWBi4m7xVLXvJqVm",
      "keyword_search_count": null,
      "keyword_search_query": "try,agents",
      "last_sold_price": 0,
      "min_bid": 1161,
      "price": 1136,
      "registered_date": "2019-10-22T00:00:00.000Z",
      "renew_price": 19.98,
      "sale_type": "auction",
      "start_date": "2026-12-02T23:30:00.000Z",
      "start_price": 15,
      "status": "active",
      "tld": "com"
    }
  ],
  "count": 30,
  "observed_at_ms": 1797167839998,
  "source_url": "https://aftermarketapi.namecheap.com/client/api/domain-search-auctions",
  "total_count": 30
}
```

### Notes

- Data comes from Namecheap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/auctions.json`](../../../catalog/models/namecheap/auctions.json) · Store page: https://www.sandbase.ai/model/namecheap/auctions
