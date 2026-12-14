# Oriane Instagram Profile Lookup API: pricing, parameters and code examples

`oriane/instagram-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.084 per call · **Modes:** sync

Pass a canonical Instagram profile URL to look up account details in Oriane's index.

## Pricing

- **$0.084 per call** (USD)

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "totalFollowersCount": 89341084,
      "averageFollowersCount": 89341084,
      "totalFollowingCount": 1005,
      "averageFollowingCount": 1005,
      "totalPostsCount": 510,
      "averagePostsCount": 510,
      "totalLikesCount": null,
      "averageLikesCount": null
    },
    "results": [
      {
        "id": "prf_b2caba553ecf8e7df48fd4ef010d",
        "platform": "instagram",
        "handle": "mrbeast",
        "displayName": "MrBeast",
        "followersCount": 89341084,
        "platformId": "2278169415",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/instagram/mrbeast/pfp.webp",
        "bio": "Watch my latest video!! 👇",
        "bioLink": "https://youtu.be/gTKS8SAwUzE?is=ajfROi9qnNjV0jMh",
        "isPrivate": false,
        "isVerified": true,
        "postsCount": 510,
        "likesCount": null,
        "followingCount": 1005,
        "locationPlatformId": "1521410468170410",
        "locationCompleteAddress": null,
        "locationLatitude": null,
        "locationLongitude": null,
        "profileUrl": "https://www.instagram.com/mrbeast/"
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 1,
      "totalCount": 1
    },
    "executionTime": 47,
    "timestamp": 1794212660241
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/instagram-profile-lookup.json`](../../../catalog/models/oriane/instagram-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/instagram-profile-lookup
