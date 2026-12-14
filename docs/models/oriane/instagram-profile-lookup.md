# Oriane Instagram Profile Lookup API: pricing, parameters and code examples

`oriane/instagram-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.084 per call · **Modes:** sync

Pass a canonical Instagram profile URL to look up account details in Oriane's index.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/instagram-profile-lookup", "url": "https://www.instagram.com/nasa/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/instagram-profile-lookup', {'url': 'https://www.instagram.com/nasa/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/instagram-profile-lookup", {
  "url": "https://www.instagram.com/nasa/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/instagram-profile-lookup", sandbase.Params{
	"url": "https://www.instagram.com/nasa/",
})
```

Same call via the path form: `POST /v1/api/oriane/instagram-profile-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical Instagram profile URL.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

Indexed Instagram profiles. Fields depend on projection: basic identity, default adds bio, account counts and location, full adds language, public email and timestamps. Includes profileUrl.

### When to use

Pass a canonical Instagram profile URL to look up account details in Oriane's index. Returns profileUrl with each match. Short links and post URLs are unsupported; empty results do not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. A lookup returns at most one row, so a default lookup costs up to 21 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/instagram-profile-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/nasa/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical Instagram profile URL. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageFollowersCount": 104313579,
      "averageFollowingCount": 92,
      "averageLikesCount": null,
      "averagePostsCount": 4927,
      "totalFollowersCount": 104313579,
      "totalFollowingCount": 92,
      "totalLikesCount": null,
      "totalPostsCount": 4927
    },
    "results": [
      {
        "bio": "Making the seemingly impossible, possible. ✨",
        "bioLink": "https://www.nasa.gov",
        "displayName": "NASA",
        "followersCount": 104313579,
        "followingCount": 92,
        "handle": "nasa",
        "id": "prf_da1e2ecfcff9e7db83435e4c470b",
        "isPrivate": false,
        "isVerified": true,
        "likesCount": null,
        "locationCompleteAddress": null,
        "locationLatitude": 0,
        "locationLongitude": 0,
        "locationPlatformId": "54971236771",
        "platform": "instagram",
        "platformId": "528817151",
        "postsCount": 4927,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/instagram/nasa/pfp.webp",
        "profileUrl": "https://www.instagram.com/nasa/"
      }
    ]
  },
  "metadata": {
    "executionTime": 232,
    "pagination": {
      "limit": 1,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797196978720
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/instagram-profile-lookup.json`](../../../catalog/models/oriane/instagram-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/instagram-profile-lookup
