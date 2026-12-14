# Namecheap Auctions API: pricing, parameters and code examples

`namecheap/auctions` · data API · Namecheap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List currently running Namecheap Market auctions; optionally filter by TLD.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns currently running expired-domain auctions from the Namecheap Market domain search feed. It delivers auction status, bid amounts, schedule timestamps, and third-party valuation estimates. The endpoint accepts an optional result limit and an optional top-level domain filter.

### Use cases

- Identify expiring domains with high backlink counts or established registration histories.
- Filter running domain auctions by a target top-level domain such as com or net.
- Track active bidding activity, current highest bids, and minimum next bid requirements.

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

### Response fields

| Field | Meaning |
|---|---|
| `auctions[].domain` | The full domain name listed in the auction. |
| `auctions[].price` | Current highest bid amount for the domain in USD. |
| `auctions[].min_bid` | Minimum allowed bid amount for the next bid in USD. |
| `auctions[].bid_count` | Total number of bids placed on this auction. |
| `auctions[].end_date` | Scheduled closing date and time of the auction in ISO 8601 UTC format. |
| `auctions[].renew_price` | Standard annual renewal fee for the domain in USD. |
| `auctions[].backlinks_count` | Number of inbound links recorded for the domain. |
| `auctions[].godaddy_value` | Third-party estimated valuation from GoDaddy in USD. |
| `auctions[].estibot_value` | Third-party estimated valuation from EstiBot in USD. |
| `total_count` | Total number of auctions matching the query criteria. |

### Notes

- The `tld` parameter accepts domain extensions without a leading dot (for example, `com` or `net`).
- Results can be restricted using the `limit` parameter, with a default example of 50.
- For detailed information on an individual domain auction, see [namecheap/auction-detail](/apis/namecheap/auction-detail).
- Data comes from Namecheap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/namecheap/auctions.json`](../../../catalog/models/namecheap/auctions.json) · Store page: https://www.sandbase.ai/model/namecheap/auctions
