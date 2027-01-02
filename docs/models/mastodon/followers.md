# Mastodon Account Followers API: pricing, parameters and code examples

`mastodon/followers` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Ffollowers#inspect)

**Price:** $0.005 per run in this example (actual price may vary) · **Modes:** sync

List accounts following a designated Mastodon profile along with their account metadata and metrics. Supply an account username, handle, or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/followers", "username": "Mastodon"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/followers', {'username': 'Mastodon'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/followers", {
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
	result, err := c.Run(ctx, "mastodon/followers", sandbase.Params{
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

Same call via the path form: `POST /v1/api/mastodon/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. Not needed when the account name already includes its server.  |
| `username` | string | yes | An account name such as Mastodon or Mastodon@mastodon.social, or a profile link. A name that includes its server is looked up there.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns public follower profiles for a specified Mastodon user in sets of 20 accounts per page. Requests accept an account name, a federated handle, or a profile link, alongside an optional instance domain. Output data includes user handles, follower and following counts, post totals, profile text, and bot indicators.

### Use cases

- Analyze the audience composition and follower demographics of public profiles.
- Audit audience lists to detect automated bot accounts across federated servers.
- Identify industry influencers and active users who track a specific organization.
- Export follower profiles to map federated social connection networks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "Mastodon@mastodon.social"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | An account name such as Mastodon or Mastodon@mastodon.social, or a profile link. A name that includes its server is looked up there. |
| `instance` | string | No | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. Not needed when the account name already includes its server. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers",
  "count": 20,
  "next_page_token": "pt1.VZtw_l0Axp57iDzwmrF5d9lauZM1yBuZX038Se-NQVtHWKtuYIZKsjlssvO6yRvAnwNr0jK6GhwD_eikcRCfSNolCZTvEp2hgmGUrvtzhotQTtgaZmxo0tJnXUfBB_jLAgDR8gAJWeeYyP102QxZ5UKrL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "avatar_url": "https://files.mastodon.social/accounts/avatars/117/857/397/800/730/250/original/4c8290eb11d8938c.png",
      "banner_url": "https://files.mastodon.social/accounts/headers/117/857/397/800/730/250/original/f21d3addfbb1e67e.jpg",
      "bio": "Sagar Digital Tech is a digital marketing brand sharing insights on SEO, Digital Marketing, Local SEO, Social Media Marketing, Website Development, GEO, AEO,...",
      "created_at": "2026-12-27T00:00:00+00:00",
      "display_name": "Sagar Digital Tech",
      "follower_count": 0,
      "following_count": 23,
      "handle": "@sagardigitaltech@mastodon.social",
      "id": "117857397800730250",
      "instance": "mastodon.social",
      "is_bot": false,
      "is_discoverable": true,
      "is_locked": false,
      "platform": "mastodon",
      "post_count": 0,
      "url": "https://mastodon.social/@sagardigitaltech",
      "username": "sagardigitaltech"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].handle` | Full federated handle of the follower account. |
| `results[].display_name` | Public display name set by the user. |
| `results[].bio` | Profile biography text of the follower. |
| `results[].follower_count` | Total count of accounts following this profile. |
| `results[].following_count` | Total count of accounts this profile follows. |
| `results[].post_count` | Number of public posts associated with the account. |
| `results[].is_bot` | Boolean flag indicating whether the profile is labeled as an automated account. |
| `pagination.has_more` | Boolean indicating whether further pages of followers exist. |
| `next_page_token` | Token required in page_token to fetch the next page of followers. |

### Notes

- The username parameter accepts a bare account name, a handle including the server (such as Mastodon@mastodon.social), or a profile URL.
- The instance parameter defaults to mastodon.social and is not required if the username already specifies a domain.
- Each page yields up to 20 accounts; pass the next_page_token value into page_token to fetch subsequent items.
- Target accounts that hide their followers return an empty results list.

### Pricing

$0.005 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/followers.json`](../../../catalog/models/mastodon/followers.json) · Store page: https://www.sandbase.ai/model/mastodon/followers
