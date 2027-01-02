# Mastodon Followed Accounts API: pricing, parameters and code examples

`mastodon/following` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Ffollowing#inspect)

**Price:** $0.005 per run in this example (actual price may vary) · **Modes:** sync

List the accounts that a target Mastodon user follows, along with their profile details and engagement metrics. Accepts an account username, full handle, or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffollowing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Ffollowing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/following", "username": "Mastodon"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/following', {'username': 'Mastodon'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/following", {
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
	result, err := c.Run(ctx, "mastodon/following", sandbase.Params{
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

Same call via the path form: `POST /v1/api/mastodon/following` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `instance` | string |  | A Mastodon server's domain, such as mastodon.social (default) or fosstodon.org. Not needed when the account name already includes its server.  |
| `username` | string | yes | An account name such as Mastodon or Mastodon@mastodon.social, or a profile link. A name that includes its server is looked up there.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the public list of profiles followed by a specified Mastodon account. It requires an account name or URL, and optionally an instance domain if not included in the handle. Responses include profile metadata, follower counts, and pagination tokens for traversing the full list.

### Use cases

- Map social graphs and connection networks between federated accounts.
- Discover active accounts and organizations relevant to a specific user's interests.
- Monitor network growth and following changes for key public figures.
- Audit followed profiles for organizational accounts to ensure brand alignment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/following" \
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
  "action": "following",
  "count": 20,
  "next_page_token": "pt1.jLBIeA7n3TubDL2X4g-BSiWuw6BUvLBeMgrpyeRErz0Cr9JfAwCZZSYdlWkD87LQLu-i8LHxcCupx2EcCQCZw3zkaJcerkbjNQSep6lW1ndsZ-Y9Ho30iUdUEl9Z9UdQqXTf8poQtp-AHjmn7HcxRL13k...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "mastodon",
  "results": [
    {
      "avatar_url": "https://files.mastodon.social/cache/accounts/avatars/110/551/446/477/147/624/original/6a20ba9f85a52fc7.png",
      "banner_url": "https://files.mastodon.social/cache/accounts/headers/110/551/446/477/147/624/original/fcb0b101987e44ae.png",
      "bio": "⁂ Independent Federated Trust and Safety - We support the people making the Social Web safer by convening and creating best practice, resources and services ...",
      "created_at": "2023-05-26T00:00:00+00:00",
      "display_name": "IFTAS",
      "follower_count": 3128,
      "following_count": 157,
      "handle": "@iftas@mastodon.iftas.org",
      "id": "110551446477147624",
      "instance": "mastodon.iftas.org",
      "is_bot": false,
      "is_discoverable": true,
      "is_locked": false,
      "last_post_at": "2026-12-23T00:00:00+00:00",
      "platform": "mastodon",
      "post_count": 2014,
      "profile_fields": [
        {
          "name": "About IFTAS",
          "value": "https://about.iftas.org"
        }
      ],
      "url": "https://mastodon.iftas.org/@iftas",
      "username": "iftas"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the followed account on its host server. |
| `results[].handle` | The full federated handle of the followed account, including its server name. |
| `results[].display_name` | The public display name shown on the user's profile. |
| `results[].bio` | The text biography or description provided on the profile. |
| `results[].follower_count` | The total number of accounts following this user. |
| `results[].following_count` | The total number of accounts this user follows. |
| `results[].post_count` | The total number of posts published by this account. |
| `results[].profile_fields[]` | Custom metadata key-value pairs listed on the user's profile, such as verified links. |
| `next_page_token` | A cursor string to supply in the subsequent request to fetch the next batch of accounts. |

### Notes

- Usernames can be formatted as a bare username, a full handle with instance domain, or a profile URL.
- Each page yields up to 20 followed accounts.
- Accounts that hide their following list return an empty results array.
- Pass the returned next_page_token into page_token with identical parameters to view subsequent pages.

### Pricing

$0.005 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/following.json`](../../../catalog/models/mastodon/following.json) · Store page: https://www.sandbase.ai/model/mastodon/following
