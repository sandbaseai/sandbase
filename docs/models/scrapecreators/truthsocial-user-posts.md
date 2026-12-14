# ScrapeCreators Truthsocial User Posts API: pricing, parameters and code examples

`scrapecreators/truthsocial-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a paginated list of posts from a Truth Social user, returning text, id, created_at, url, content, account info, media_attachments, card link previews, replies_count, reblogs_count, and favourites_count.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/truthsocial-user-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/truthsocial-user-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/truthsocial-user-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/truthsocial-user-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/truthsocial-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `handle` | string |  | Truth Social username.  |
| `user_id` | string |  | Truth Social user id. Use this for faster response times. Trumps is 107780257626128497. It is the 'id' field in the profile endpoint.  |
| `next_max_id` | string |  | Used to paginate to next page.  |

## Details

This API retrieves a paginated feed of posts published by a specific Truth Social user. It accepts either the user's handle or numeric account ID, along with optional pagination and trimming flags. The response returns an array of post objects containing post content, media, timestamps, and engagement counts.

### Use cases

- Monitoring new public statements and updates published by public figures on Truth Social.
- Tracking post engagement metrics such as replies, reblogs, and favorites over time.
- Archiving user posts and associated media attachments for research or compliance purposes.
- Aggregating social feed content into centralized media monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/truthsocial-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | No | Truth Social username. |
| `user_id` | string | No | Truth Social user id. Use this for faster response times. Trumps is 107780257626128497. It is the 'id' field in the profile endpoint. |
| `next_max_id` | string | No | Used to paginate to next page. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `success` | Boolean flag indicating whether the API request succeeded. |
| `posts` | Array containing post objects published by the targeted account. |

### Notes

- Provide either `handle` or `user_id`; passing `user_id` results in faster query execution.
- Paginate through results by taking the `next_max_id` value from the response and passing it into the next request's `next_max_id` parameter.
- Set `trim` to `true` to receive a condensed post payload with omitted secondary attributes.
- For fetching details on a single specific status update, use [scrapecreators/truthsocial-post](/apis/scrapecreators/truthsocial-post).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/truthsocial-user-posts.json`](../../../catalog/models/scrapecreators/truthsocial-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/truthsocial-user-posts
