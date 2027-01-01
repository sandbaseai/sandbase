# LinkedIn Company Posts API (linkedin/company-posts): pricing, parameters and code examples

`linkedin/company-posts` · data API · LinkedIn · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/linkedin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=linkedin%2Fcompany-posts#inspect)

**Price:** variable (reference: $0.0029) · **Modes:** sync

List a LinkedIn company page's recent posts by URL: full text, canonical link, publish date, author, engagement counts with a per-reaction breakdown, and attached media.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0029**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fcompany-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fcompany-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linkedin/company-posts", "url": "https://www.linkedin.com/company/stripe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('linkedin/company-posts', {'url': 'https://www.linkedin.com/company/stripe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("linkedin/company-posts", {
  "url": "https://www.linkedin.com/company/stripe"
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
	result, err := c.Run(ctx, "linkedin/company-posts", sandbase.Params{
		"url": "https://www.linkedin.com/company/stripe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/linkedin/company-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Full LinkedIn company page URL.  |
| `limit` | integer |  | Maximum number of posts to return. default `10`; range 1–50 |
| `postedLimit` | string |  | Only return posts published within this window (default any). one of: `any`, `1h`, `24h`, `week`, `month`, `3months`, `6months`, `year` |
| `includeReposts` | boolean |  | Include reposts (posts shared without an added comment). Defaults to true; set false to exclude them.  |
| `includeQuotePosts` | boolean |  | Include quote posts (posts shared with an added comment). Defaults to true; set false to exclude them.  |

## Details

Returns a list of recent posts from a LinkedIn company page. Each post includes text, links, a publish timestamp, author details, engagement counts and attached media. It needs the full company page URL in `url`.

### Use cases

- Track what a competitor posts on LinkedIn and which posts get the most likes, comments and shares.
- Build a feed of a company's announcements for a monitoring dashboard.
- Compare reaction types across posts to see which content gets praise or empathy rather than plain likes.
- Collect post images and links from a brand page for a content audit.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/linkedin/company-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.linkedin.com/company/stripe", "limit": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Full LinkedIn company page URL. |
| `includeQuotePosts` | boolean | No | Include quote posts (posts shared with an added comment). Defaults to true; set false to exclude them. |
| `includeReposts` | boolean | No | Include reposts (posts shared without an added comment). Defaults to true; set false to exclude them. |
| `limit` | integer | No | Maximum number of posts to return. |
| `postedLimit` | string | No | Only return posts published within this window (default any). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "author": {
          "id": "2135371",
          "image": "https://media.licdn.com/dms/image/v2/D560BAQE2ZfJyfn-VCg/company-logo_400_400/B5…",
          "linkedinUrl": "https://www.linkedin.com/company/stripe/",
          "name": "Stripe",
          "type": "company",
          "universalName": "stripe"
        },
        "contentAttributes": [],
        "createdUtc": 1793605643,
        "engagement": {
          "comments": 10,
          "likes": 872,
          "reactions": [],
          "shares": 29
        },
        "id": "7522927325529862144",
        "postImages": [],
        "postVideo": null,
        "repostAuthorName": "Stripe",
        "repostAuthorUniversalName": "stripe",
        "repostAuthorUrl": "https://www.linkedin.com/company/stripe/",
        "repostCreatedUtc": 1793605643,
        "shareUrl": "https://www.linkedin.com/posts/jefftitterton_congratulations-to-kimi-antonelli-o…"
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.items[].id` | ID of the post, as a string. |
| `data.items[].text` | Post text. Long posts may be shortened in the sample. |
| `data.items[].url / data.items[].shareUrl` | Link to the post on LinkedIn. |
| `data.items[].createdUtc` | Publish time as a Unix timestamp in seconds. |
| `data.items[].author.name / data.items[].author.universalName / data.items[].author.linkedinUrl` | Name, URL slug and page link of the company that published the post. |
| `data.items[].engagement.likes / data.items[].engagement.comments / data.items[].engagement.shares` | Counts of likes, comments and shares for the post. |
| `data.items[].engagement.reactions[].type / data.items[].engagement.reactions[].count` | Reaction breakdown, such as `LIKE`, `EMPATHY` or `PRAISE`, with the count for each. The list can be empty. |
| `data.items[].postImages[].url` | Link to an image attached to the post. Each image also has `width` and `height`. |
| `data.items[].contentAttributes[]` | Mentions inside the text. Each entry has a `type` such as `COMPANY_NAME` or `PROFILE_MENTION`, plus `start` and `length` for its position in `text`. |
| `data.items[].repostAuthorName / data.items[].repostAuthorUrl / data.items[].repostCreatedUtc` | Present on reposted items. They name the account tied to the repost and give a timestamp. |

### Notes

- Use the full company page URL, such as `https://www.linkedin.com/company/stripe`. Get the company page URL from [LinkedIn Company Search](search-companies.md).
- Set `limit` from 1 to 50 (default 10). Use `postedLimit` to restrict posts to a time window.
- Set `includeReposts` or `includeQuotePosts` to `false` to leave those post types out.
- To read a single post in more detail, call [LinkedIn Post](post.md) with the post `url`. To read its comments, call [LinkedIn Post Comments](post-comments.md).

### Pricing

Billed at the actual cost of each call, about $0.0029 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/linkedin/company-posts.json`](../../../catalog/models/linkedin/company-posts.json) · Store page: https://www.sandbase.ai/model/linkedin/company-posts
