# TikTok Comment Replies API (tiktok/post-sub-comment): pricing, parameters and code examples

`tiktok/post-sub-comment` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tiktok.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fpost-sub-comment#inspect)

**Price:** $0.014286 per call · **Modes:** sync

Get replies to a specific comment on a TikTok post with cursor pagination. Use it to inspect threaded discussions and continue through reply pages for a known post comment.

## Pricing

- **$0.014286 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fpost-sub-comment#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fpost-sub-comment#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/post-sub-comment", "awemeId": "7701102965385383199", "commentId": "1650470666299398"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/post-sub-comment', {'awemeId': '7701102965385383199', 'commentId': '1650470666299398'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/post-sub-comment", {
  "awemeId": "7701102965385383199",
  "commentId": "1650470666299398"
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
	result, err := c.Run(ctx, "tiktok/post-sub-comment", sandbase.Params{
		"awemeId": "7701102965385383199",
		"commentId": "1650470666299398",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/post-sub-comment` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Pagination cursor. Start with '0'. default `"0"` |
| `awemeId` | string | yes | The unique ID of the TikTok post.  |
| `commentId` | string | yes | The unique ID of the comment to retrieve replies for.  |

## Details

Returns the replies to one comment on a TikTok post. You send the post ID (`awemeId`) and the parent comment ID (`commentId`). Results come in pages, controlled by `cursor`.

### Use cases

- Read the full reply thread under a single TikTok comment.
- Walk through every reply page of a busy comment by passing the cursor forward.
- Check whether a known comment has any replies before you collect more data.
- Archive a threaded discussion for moderation or research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/post-sub-comment" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"awemeId": "7701102965385383199", "commentId": "1650470666299398"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `awemeId` | string | Yes | The unique ID of the TikTok post. |
| `commentId` | string | Yes | The unique ID of the comment to retrieve replies for. |
| `cursor` | string | No | Pagination cursor. Start with '0'. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [],
  "cursor": 0,
  "extra": {
    "fatal_item_ids": [],
    "logid": "20261103074409E041FC3BC7C8170221E3",
    "now": 1793691849000
  },
  "has_more": 0,
  "log_pb": {
    "impr_id": "20261103074409E041FC3BC7C8170221E3"
  },
  "status_code": 0,
  "status_msg": "",
  "total": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments` | List of reply objects for the requested comment. It is an empty list in the sample response, which means that comment had no replies to return. |
| `has_more` | Paging flag. `0` means there are no more reply pages after this one. |
| `cursor` | Cursor value returned with this page. Use it as the `cursor` of your next request when `has_more` is not `0`. |
| `total` | Total count reported with the reply list. It is `0` in the sample response. |
| `status_code / status_msg` | Result status of the call. `status_code` is `0` and `status_msg` is empty in the sample response. |
| `extra.fatal_item_ids` | List of item IDs flagged in the response. It is empty in the sample response. |
| `log_pb.impr_id` | Request identifier. It matches `extra.logid` in the sample response. |

### Notes

- `awemeId` is the ID of the TikTok post. `commentId` is the ID of the parent comment whose replies you want.
- Start with `cursor` set to `"0"`. Send the returned `cursor` on the next call while `has_more` is not `0`.
- A reply-free comment returns `status_code` `0` with an empty `comments` list.

### Pricing

$0.014286 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tiktok/post-sub-comment.json`](../../../catalog/models/tiktok/post-sub-comment.json) · Store page: https://www.sandbase.ai/model/tiktok/post-sub-comment
