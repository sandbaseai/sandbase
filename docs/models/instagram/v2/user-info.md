# Instagram User Profile API (instagram/v2/user-info): pricing, parameters and code examples

`instagram/v2/user-info` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv2%2Fuser-info#inspect)

**Price:** $0.002 per call (free daily quota) · **Modes:** sync

Get an Instagram user profile by username or user ID: full name, bio, website, follower, following and post counts, verification and category.

## Pricing

- **$0.002 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=instagram%2Fv2%2Fuser-info) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=instagram%2Fv2%2Fuser-info)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fuser-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv2%2Fuser-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v2/user-info", "username": "instagram"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v2/user-info', {'username': 'instagram'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v2/user-info", {
  "username": "instagram"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "instagram/v2/user-info", sandbase.Params{
		"username": "instagram",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v2/user-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string |  | User ID (either username or user_id required)  |
| `username` | string |  | Username (either username or user_id required)  |

## Details

Get an Instagram profile by username or numeric user ID: full name, bio, follower, following and post counts, account type, category, verification and privacy flags, and the link in bio.

### Use cases

- Screen influencers by audience size and account type.
- Enrich a list of handles with profile data.
- Check whether an account is private or verified before collecting posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v2/user-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | No | User ID (either username or user_id required) |
| `username` | string | No | Username (either username or user_id required) |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "id": "528817151",
    "username": "nasa",
    "full_name": "NASA",
    "biography": "Making the seemingly impossible, possible. ✨",
    "follower_count": 104426390,
    "following_count": 90,
    "media_count": 4987,
    "is_private": false,
    "is_verified": true,
    "is_business": true,
    "category": "",
    "external_url": "https://www.nasa.gov"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.id` | Numeric user ID. |
| `data.username / full_name / biography` | Handle, display name and bio. |
| `data.follower_count / following_count / media_count` | Followers, accounts followed and posts. |
| `data.is_private / is_verified / is_business` | Account flags. |
| `data.category` | Business or creator category when set. |
| `data.external_url` | Link in bio. |

### Notes

- Pass either `username` (without `@`) or `user_id`.
- Accounts that do not exist fail and are not charged.

### Pricing

$0.002 per successful call. Failed calls, including lookups whose target does not exist, are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [Instagram Reels Search](search-reels.md): Search Instagram Reels by keyword: reel IDs, captions, creators, play, like and comment counts, with pagination.
- [Get comment replies](comment-replies.md): Get list of replies to a comment Need to get comment ID from fetch_post_comments first Support pagination.
- [General search](general-search.md): Perform general search on Instagram by keyword Support pagination.

---
Machine-readable: [`catalog/models/instagram/v2/user-info.json`](../../../../catalog/models/instagram/v2/user-info.json) · Store page: https://www.sandbase.ai/model/instagram/v2/user-info
