# Mastodon Account Details API: pricing, parameters and code examples

`mastodon/profile` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get profile metadata, statistics, and bio details for a specific Mastodon user handle and instance.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/profile", "username": "Mastodon"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/profile', {'username': 'Mastodon'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/profile", {
  "username": "Mastodon"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "mastodon/profile", sandbase.Params{
		"username": "Mastodon",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `instance` | string |  | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep…  |
| `username` | string | yes | Specifies the Mastodon account handle or full user@instance format, with an optional leading @ symbol. Providing a short handle without specifying an instance defaults to mastodon.social, and identical usernames across…  |

## Details

This endpoint returns public account metadata, including bio descriptions, avatar URLs, post totals, and follower metrics. It requires a username handle and accepts an optional instance domain.

### Use cases

- Track changes in follower numbers and post totals over time.
- Verify account details and display names across federated instances.
- Show account avatars and bios inside external analytics dashboards.
- Review account registration timestamps and server domains for profile research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "Mastodon@mastodon.social"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Mastodon account handle or full user@instance format, with an optional leading @ symbol. Providing a short handle without specifying an instance defaults to mastodon.social, and identical usernames across different instances represent distinct accounts. |
| `instance` | string | No | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep the two values consistent. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "mastodon",
  "results": {
    "avatar_url": "https://files.mastodon.social/accounts/avatars/000/013/179/original/b4ceb19c9c54ec7e.png",
    "bio": "Our mission is to connect the world through thriving online communities.\n\nThis is the primary account for the Mastodon project.\n\nFor technical software updat...",
    "created_at": "2016-11-23T00:00:00+00:00",
    "display_name": "Mastodon",
    "follower_count": 882529,
    "following_count": 51,
    "handle": "@Mastodon@mastodon.social",
    "instance": "mastodon.social",
    "platform": "mastodon",
    "post_count": 575,
    "url": "https://mastodon.social/@Mastodon",
    "username": "Mastodon"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.username` | The local username assigned on the host instance. |
| `results.display_name` | The public display name set by the user. |
| `results.handle` | The full account handle including the username and instance domain. |
| `results.bio` | The user bio or account description text. |
| `results.avatar_url` | The direct web link to the account avatar image. |
| `results.follower_count` | The total number of accounts following this user. |
| `results.following_count` | The total number of accounts this user follows. |
| `results.post_count` | The total count of public posts shared by the account. |
| `results.created_at` | The timestamp indicating when the profile registered on the instance. |
| `results.url` | The web address of the public profile page. |

### Notes

- Usernames provided without a specified instance domain default to mastodon.social.
- Supplying an explicit instance parameter overrides any domain name formatted inside the username string.
- Usernames may optionally include a leading @ symbol.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/profile.json`](../../../catalog/models/mastodon/profile.json) · Store page: https://www.sandbase.ai/model/mastodon/profile
