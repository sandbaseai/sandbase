# LinkedIn Company Posts API (linkedin/web-v2/company-posts): pricing, parameters and code examples

`linkedin/web-v2/company-posts` · data API · LinkedIn · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/linkedin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=linkedin%2Fweb-v2%2Fcompany-posts#inspect)

**Price:** $0.05 per call · **Modes:** sync

Returns posts from a LinkedIn organization page using the company URL. Supports ordering by top or recent posts and offset or token pagination.

## Pricing

- **$0.05 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fweb-v2%2Fcompany-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=linkedin%2Fweb-v2%2Fcompany-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<url>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linkedin/web-v2/company-posts", "url": "<url>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('linkedin/web-v2/company-posts', {'url': '<url>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("linkedin/web-v2/company-posts", {
  "url": "<url>"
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
	result, err := c.Run(ctx, "linkedin/web-v2/company-posts", sandbase.Params{
		"url": "<url>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/linkedin/web-v2/company-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Company URL.  |
| `start` |  |  | Pagination offset — 0 for page 1, 50 for page 2, and so on.  |
| `sort_by` |  |  | top or recent.  |
| `pagination_token` |  |  | Token from the `paging` object of the previous response.  |

## Details

Retrieve posts from a company's profile by supplying the organization `url`. Adjust feed ordering with `sort_by` and manage multi-page results using `start` or `pagination_token`.

### Use cases

- Monitor recent announcements and feed activity from target company pages.
- Analyze post performance trends by reviewing entries ranked as top content.
- Aggregate competitor content feeds into marketing intelligence dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/linkedin/web-v2/company-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "<url>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Company URL. |
| `start` | string | No | Pagination offset — 0 for page 1, 50 for page 2, and so on. |
| `sort_by` | string | No | top or recent. |
| `pagination_token` | string | No | Token from the `paging` object of the previous response. |

### Notes

- Set `sort_by` to `top` or `recent` to adjust output order.
- Paginate using `start` in increments of 50 or by passing the `pagination_token` returned in the previous response.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [LinkedIn Company Profile](company-profile.md): Returns LinkedIn company profile details, including affiliated organizations, using a direct company page URL.
- [LinkedIn Job Details](job-detail.md): Returns detailed information for a specific LinkedIn job posting via its URL.
- [LinkedIn Post Comments](post-comments.md): Returns comments for a specific LinkedIn post using its activity URN.

---
Machine-readable: [`catalog/models/linkedin/web-v2/company-posts.json`](../../../../catalog/models/linkedin/web-v2/company-posts.json) · Store page: https://www.sandbase.ai/model/linkedin/web-v2/company-posts
