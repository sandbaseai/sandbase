# Oriane Tiktok Profile Lookup API: pricing, parameters and code examples

`oriane/tiktok-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.084 per call · **Modes:** sync

Pass a canonical TikTok profile URL to look up account details in Oriane's index.

## Pricing

- **$0.084 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/tiktok-profile-lookup", "url": "https://www.tiktok.com/@nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/tiktok-profile-lookup', {'url': 'https://www.tiktok.com/@nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/tiktok-profile-lookup", {
  "url": "https://www.tiktok.com/@nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/tiktok-profile-lookup", sandbase.Params{
	"url": "https://www.tiktok.com/@nasa",
})
```

Same call via the path form: `POST /v1/api/oriane/tiktok-profile-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok profile URL.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

Indexed TikTok profiles. Fields depend on projection: basic identity, default adds bio, account counts and location, full adds language, public email and timestamps. Includes profileUrl.

### When to use

Pass a canonical TikTok profile URL to look up account details in Oriane's index. Returns profileUrl with each match. Short links and post URLs are unsupported; empty results do not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. A lookup returns at most one row, so a default lookup costs up to 21 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/tiktok-profile-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok profile URL. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "totalFollowersCount": 141200000,
      "averageFollowersCount": 141200000,
      "totalFollowingCount": 355,
      "averageFollowingCount": 355,
      "totalPostsCount": 474,
      "averagePostsCount": 474,
      "totalLikesCount": 1500000000,
      "averageLikesCount": 1500000000
    },
    "results": [
      {
        "id": "prf_6ecc76267ab86ae0b3b76390ff6e",
        "platform": "tiktok",
        "handle": "mrbeast",
        "displayName": "MrBeast",
        "followersCount": 141200000,
        "platformId": "6614519312189947909",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/tiktok/mrbeast/pfp.webp",
        "bio": "Checkout My New Book!👇",
        "bioLink": "http://themostdangerousgames.com",
        "isPrivate": false,
        "isVerified": true,
        "postsCount": 474,
        "likesCount": 1500000000,
        "followingCount": 355,
        "locationPlatformId": null,
        "locationCompleteAddress": null,
        "locationLatitude": null,
        "locationLongitude": null,
        "profileUrl": "https://www.tiktok.com/@mrbeast"
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 1,
      "totalCount": 1
    },
    "executionTime": 52,
    "timestamp": 1794212660677
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/tiktok-profile-lookup.json`](../../../catalog/models/oriane/tiktok-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/tiktok-profile-lookup
