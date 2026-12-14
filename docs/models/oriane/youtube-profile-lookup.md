# Oriane Youtube Profile Lookup API: pricing, parameters and code examples

`oriane/youtube-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.084 per call · **Modes:** sync

Pass a canonical YouTube profile URL to look up account details in Oriane's index.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/youtube-profile-lookup", "url": "https://www.youtube.com/@NASA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/youtube-profile-lookup', {'url': 'https://www.youtube.com/@NASA'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/youtube-profile-lookup", {
  "url": "https://www.youtube.com/@NASA"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/youtube-profile-lookup", sandbase.Params{
	"url": "https://www.youtube.com/@NASA",
})
```

Same call via the path form: `POST /v1/api/oriane/youtube-profile-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube profile URL.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

Indexed YouTube profiles. Fields depend on projection: basic identity, default adds bio, account counts and location, full adds language, public email and timestamps. Includes profileUrl.

### When to use

Pass a canonical YouTube profile URL to look up account details in Oriane's index. Returns profileUrl with each match. Short links and post URLs are unsupported; empty results do not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. A lookup returns at most one row, so a default lookup costs up to 21 credits. Empty results cost zero.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/youtube-profile-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/@NASA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube profile URL. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageFollowersCount": 15200000,
      "averageFollowingCount": null,
      "averageLikesCount": null,
      "averagePostsCount": 6213,
      "totalFollowersCount": 15200000,
      "totalFollowingCount": null,
      "totalLikesCount": null,
      "totalPostsCount": 6213
    },
    "results": [
      {
        "bio": "NASA's mission is to pioneer the future in space exploration, scientific discovery, and aeronautics research.\r\n\r\nTo do that, we have worked around the world—...",
        "bioLink": "https://nasa.gov",
        "displayName": "NASA",
        "followersCount": 15200000,
        "followingCount": null,
        "handle": "nasa",
        "id": "prf_8f60c2e1c94819faa0a9340baed1",
        "isPrivate": false,
        "isVerified": true,
        "likesCount": null,
        "locationCompleteAddress": null,
        "locationLatitude": null,
        "locationLongitude": null,
        "locationPlatformId": null,
        "platform": "youtube",
        "platformId": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "postsCount": 6213,
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/youtube/nasa/pfp.webp",
        "profileUrl": "https://www.youtube.com/@nasa"
      }
    ]
  },
  "metadata": {
    "executionTime": 108,
    "pagination": {
      "limit": 1,
      "offset": 0,
      "totalCount": 1
    },
    "timestamp": 1797196981962
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-profile-lookup.json`](../../../catalog/models/oriane/youtube-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-profile-lookup
