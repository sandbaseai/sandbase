# Yahoo Auctions Japan Seller API: pricing, parameters and code examples

`yahoo-auctions-jp/seller` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search or item returned a seller user_id and you need the seller's rating or profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/seller", "user_id": "9jcQUKebFGczJZLsPU7wMH4WLBWWZ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-auctions-jp/seller', {'user_id': '9jcQUKebFGczJZLsPU7wMH4WLBWWZ'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("yahoo-auctions-jp/seller", {
  "user_id": "9jcQUKebFGczJZLsPU7wMH4WLBWWZ"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "yahoo-auctions-jp/seller", sandbase.Params{
	"user_id": "9jcQUKebFGczJZLsPU7wMH4WLBWWZ",
})
```

Same call via the path form: `POST /v1/api/yahoo-auctions-jp/seller` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | Seller aucUserId, e.g. G1isDADHY6ku2b2KoEY39uTc6ELGv. Pattern: ^[A-Za-z0-9_-]{1,40}$.  |

## Details

The Yahoo Auctions Japan Seller API returns public seller profile information, including verification flags, display names, and transaction ratings. It requires a single parameter, the seller's aucUserId string.

### Use cases

- Check a seller's rating total and positive feedback ratio before placing a bid.
- Verify whether a seller is an officially registered business store or identity-verified via eKYC.
- Identify sellers flagged for fast shipping to filter preferred merchants.
- Retrieve the seller profile message and direct web listing URL for display in an auction browser.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/seller" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "9jcQUKebFGczJZLsPU7wMH4WLBWWZ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Seller aucUserId, e.g. G1isDADHY6ku2b2KoEY39uTc6ELGv. Pattern: ^[A-Za-z0-9_-]{1,40}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "JP",
  "display_name": "ois********",
  "icon_url": "https://s.yimg.jp/images/account/sp/img/display_name/user/128/00.png",
  "is_ekyc_verified": false,
  "is_speed_shipping": true,
  "is_store": false,
  "listings_url": "https://auctions.yahoo.co.jp/seller/9jcQUKebFGczJZLsPU7wMH4WLBWWZ?user_type=c",
  "observed_at_ms": 1797167728326,
  "profile_message": "",
  "rating": {
    "good_ratio": 0.995,
    "status": "RATED",
    "total": 1975,
    "url": "https://auctions.yahoo.co.jp/jp/show/rating?auc_user_id=9jcQUKebFGczJZLsPU7wMH4WLBWWZ"
  },
  "user_id": "9jcQUKebFGczJZLsPU7wMH4WLBWWZ"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `display_name` | Public or masked display name associated with the seller's account. |
| `is_ekyc_verified` | Boolean indicating whether the seller has completed electronic Know Your Customer verification. |
| `is_speed_shipping` | Boolean flag indicating whether the seller is recognized for fast order dispatch. |
| `is_store` | Boolean indicating whether the account is a commercial store account rather than an individual seller. |
| `listings_url` | Direct URL to the seller's full listing page on Yahoo! Auctions Japan. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when this seller profile snapshot was captured. |
| `rating.good_ratio` | Ratio of positive ratings to total ratings, represented as a decimal between 0 and 1. |
| `rating.total` | Total count of ratings received by the seller across all transactions. |
| `rating.status` | Status string of the seller's feedback profile, such as RATED. |

### Notes

- The user_id must be a string matching the pattern ^[A-Za-z0-9_-]{1,40}$.
- To retrieve seller IDs from active listings, query [yahoo-auctions-jp/item](/apis/yahoo-auctions-jp/item).
- This endpoint returns profile details only; to retrieve the seller's actual item listings, supply the seller_id to [yahoo-auctions-jp/search](/apis/yahoo-auctions-jp/search).
- Data comes from Yahoo Auctions Japan and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/seller.json`](../../../catalog/models/yahoo-auctions-jp/seller.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/seller
