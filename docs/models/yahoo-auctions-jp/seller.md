# Yahoo Auctions Japan Seller API: pricing, parameters and code examples

`yahoo-auctions-jp/seller` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search or item returned a seller user_id and you need the seller's rating or profile.

## Pricing

- **$0.01 per call** (USD)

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

Public profile of a Yahoo! Auctions seller by aucUserId: display name, store/eKYC flags, rating total and positive ratio, profile message and the URL of the seller's listings. Use search with seller_id for the listings themselves.

### When to use

After search or item returned a seller user_id and you need the seller's rating or profile.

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

### Notes

- Data comes from Yahoo Auctions Japan through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/seller.json`](../../../catalog/models/yahoo-auctions-jp/seller.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/seller
