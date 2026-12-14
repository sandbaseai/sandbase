# Oriane Youtube Profile Lookup API: pricing, parameters and code examples

`oriane/youtube-profile-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.084 per call · **Modes:** sync

Pass a canonical YouTube profile URL to look up account details in Oriane's index.

## Pricing

- **$0.084 per call** (USD)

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "totalFollowersCount": 525000000,
      "averageFollowersCount": 525000000,
      "totalFollowingCount": null,
      "averageFollowingCount": null,
      "totalPostsCount": 1011,
      "averagePostsCount": 1011,
      "totalLikesCount": null,
      "averageLikesCount": null
    },
    "results": [
      {
        "id": "prf_3fa3451ed320672bb7b9a41091f2",
        "platform": "youtube",
        "handle": "mrbeast",
        "displayName": "MrBeast",
        "followersCount": 525000000,
        "platformId": "UCX6OQ3DkcsbYNE6H8uQQuVA",
        "profilePictureUrl": "https://social-catalog-static.oriane.xyz/oriane-handles/youtube/mrbeast/pfp.webp",
        "bio": "SUBSCRIBE FOR A COOKIE!\nNew MrBeast or MrBeast Gaming video every single Saturday at noon eastern time!\nAccomplishments:\n- Raised $20,000,000 To Plant 20,000...",
        "bioLink": "https://instagram.com/mrbeast",
        "isPrivate": false,
        "isVerified": true,
        "postsCount": 1011,
        "likesCount": null,
        "followingCount": null,
        "locationPlatformId": null,
        "locationCompleteAddress": "United States",
        "locationLatitude": null,
        "locationLongitude": null,
        "profileUrl": "https://www.youtube.com/@mrbeast"
      }
    ]
  },
  "metadata": {
    "pagination": {
      "offset": 0,
      "limit": 1,
      "totalCount": 1
    },
    "executionTime": 122,
    "timestamp": 1796942102695
  }
}
```

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-profile-lookup.json`](../../../catalog/models/oriane/youtube-profile-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-profile-lookup
