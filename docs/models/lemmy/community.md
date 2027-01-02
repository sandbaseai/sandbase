# Lemmy Community Posts API: pricing, parameters and code examples

`lemmy/community` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fcommunity#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List posts from a specified Lemmy community with sorting and pagination options. Accepts community names or cross-instance identifiers in name@instance format.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcommunity#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcommunity#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/community", "community": "technology"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/community', {'community': 'technology'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/community", {
  "community": "technology"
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
	result, err := c.Run(ctx, "lemmy/community", sandbase.Params{
		"community": "technology",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/community` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `instance` | string |  | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name.  |
| `community` | string | yes | Specifies the community name or the cross-instance identifier in name@instance format. In the community action, it lists community posts; in the comments action, it fetches posts from the community and expands their…  |
| `top_range` | string |  | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns posts from a selected community across federated Lemmy instances. It requires a community identifier and supports optional instance selection, sorting modes, and time windows. Responses provide full post metadata including text content, engagement counts, author details, and shared links.

### Use cases

- Monitor active discussions and trending topics within specific interest groups.
- Collect community post metrics and vote scores for engagement analysis.
- Aggregate external news links and discussion threads shared to a community.
- Archive community post histories including text bodies, media links, and timestamps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/community" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"community": "technology@lemmy.world"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `community` | string | Yes | Specifies the community name or the cross-instance identifier in name@instance format. In the community action, it lists community posts; in the comments action, it fetches posts from the community and expands their comments rather than querying a single post URL directly. |
| `instance` | string | No | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments. |
| `top_range` | string | No | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "community",
  "count": 20,
  "next_page_token": "pt1.PFEkC2JjuJX4JF4ZSPGouwN5ax89PsrqRffr3KCrTpifY3OjgiAd6NjqHuLbKeUdCcAaEGt6ju1IemcQjRtcKo3EcLHZuJdUTRsWFBZcAsStQpJLUlQV9fFvryOBLowFkZ05OttT4Swi3z7xxKPNuTIQF...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_url": "https://lemmy.world/u/L3s",
      "author_username": "L3s",
      "body": "Tldr: The rule that we changed is rule #10, which now extends to comments and not just posts. Also some automod report rules for mod visibility. \n\nWe've rece...",
      "comment_count": 21,
      "community": "technology",
      "community_url": "https://lemmy.world/c/technology",
      "downvote_count": 0,
      "id": "56243146",
      "instance": "lemmy.world",
      "is_featured": true,
      "is_locked": false,
      "is_nsfw": false,
      "platform": "lemmy",
      "posted_at": "2026-12-26T22:02:02+00:00",
      "score": 224,
      "title": "Rule Change to Counter AI Responses",
      "upvote_count": 224,
      "url": "https://lemmy.world/post/56243146"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token passed to subsequent queries to retrieve the next page of results. |
| `results[].id` | Unique identifier of the post. |
| `results[].title` | Headline or title text of the post. |
| `results[].author_username` | Username of the account that submitted the post. |
| `results[].body` | Text content of the post submission. |
| `results[].comment_count` | Total count of comments submitted under the post. |
| `results[].score` | Net score calculated from upvotes minus downvotes. |
| `results[].posted_at` | Timestamp indicating when the post appeared, formatted in ISO 8601. |
| `results[].external_url` | Outbound URL linked within the post, if present. |

### Notes

- The community parameter accepts either a simple community name or a federated name@instance identifier.
- To paginate, pass the next_page_token value into the page_token parameter on subsequent queries while keeping other parameters identical.
- The limit parameter accepts integer values from 1 to 200 with a default of 20.
- The top_range parameter filters results by time window only when sort is set to top.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/community.json`](../../../catalog/models/lemmy/community.json) · Store page: https://www.sandbase.ai/model/lemmy/community
