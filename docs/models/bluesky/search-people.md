# Bluesky User Search API (bluesky/search-people): pricing, parameters and code examples

`bluesky/search-people` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fsearch-people#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for Bluesky user accounts matching a query term. Returns profile records with usernames, display names, bios, and identifiers.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fsearch-people#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bluesky%2Fsearch-people#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/search-people", "keyword": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/search-people', {'keyword': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bluesky/search-people", {
  "keyword": "coffee"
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
	result, err := c.Run(ctx, "bluesky/search-people", sandbase.Params{
		"keyword": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bluesky/search-people` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies user or account search terms for the search_people action. This endpoint returns matching user profile results and does not search post text; use user_posts with a complete handle to retrieve posts.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns Bluesky user profiles matching a search keyword. It provides account metadata such as display names, handles, profile descriptions, avatars, and registration timestamps. A search keyword is required, with optional parameters to control pagination and the number of results returned.

### Use cases

- Locate public figures and brand accounts across Bluesky by name or handle.
- Discover creators and topic specialists based on terms in profile bios.
- Retrieve decentralized identifiers (DIDs) for specific accounts using search terms.
- Identify potential brand impersonation or duplicate profiles on the network.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/search-people" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies user or account search terms for the search_people action. This endpoint returns matching user profile results and does not search post text; use user_posts with a complete handle to retrieve posts. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_people",
  "count": 20,
  "next_page_token": "pt1.4S6NH4ryXZpJWBdwvMyEvnrTLT5zIVVl7BJSoLqcct_yA5nfB4_gd2-gLffbwEzmJ0XpGuactEn8uwFzm2MQu10rOgZgX2the7b4PQWRtTmsUUI2qY-jrwzjt4jb8RCfEzDMTQVF94gj1cwCYg1l4MGlS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bluesky",
  "results": [
    {
      "avatar_url": "https://cdn.bsky.app/img/avatar/plain/did:plc:moqrpvw3s7l3eh7bjfmnkkwm/bafkreig5oexf57gjmcaza4lgbyxrx6vochpvzgljmkyh7da6pbah6ahmxu",
      "bio": "🔞NSFW🔞 (They, Them)\nNSFW art so 18+ Only. Minors will be blocked.\n☆.｡• http://patreon.com/CoffeeSoda ｡•.☆\n\n-ˋˏ https://coffeesoda.art ˎˊ-\n\n- Coffee Sex Toy! ...",
      "display_name": "CoffeeSoda",
      "joined_at": "2023-07-24T18:05:11.575000+00:00",
      "platform": "bluesky",
      "url": "https://bsky.app/profile/coffeesoda.art",
      "user_id": "did:plc:moqrpvw3s7l3eh7bjfmnkkwm",
      "username": "coffeesoda.art"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of profile records returned in the current response. |
| `next_page_token` | Token string passed to retrieve the next page of search results. |
| `pagination.has_more` | Indicates whether additional search result pages are available. |
| `results[].user_id` | Decentralized identifier (DID) assigned to the Bluesky account. |
| `results[].username` | Account handle, such as a custom domain or bsky.social address. |
| `results[].display_name` | Public name displayed on the user's profile. |
| `results[].bio` | Biography text displayed on the user's profile. |
| `results[].avatar_url` | URL pointing to the user's profile image. |
| `results[].joined_at` | ISO 8601 timestamp representing when the account registered. |
| `results[].url` | Direct URL to the account profile on Bluesky. |

### Notes

- The search evaluates profile handles, display names, and bio text, not post content.
- The limit parameter accepts an integer between 1 and 200, defaulting to 20.
- Pass the next_page_token into page_token to fetch successive pages; tokens expire after 24 hours.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/search-people.json`](../../../catalog/models/bluesky/search-people.json) · Store page: https://www.sandbase.ai/model/bluesky/search-people
