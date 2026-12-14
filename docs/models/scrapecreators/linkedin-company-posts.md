# ScrapeCreators Linkedin Company Posts API: pricing, parameters and code examples

`scrapecreators/linkedin-company-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Retrieves paginated posts from a LinkedIn company or school page, including each post's URL, ID, publication date, and full text content.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/linkedin-company-posts", "url": "https://www.linkedin.com/company/google"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/linkedin-company-posts', {'url': 'https://www.linkedin.com/company/google'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/linkedin-company-posts", {
  "url": "https://www.linkedin.com/company/google"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/linkedin-company-posts", sandbase.Params{
	"url": "https://www.linkedin.com/company/google",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/linkedin-company-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The LinkedIn company (/company/) or school (/school/) page URL, for example https://www.linkedin.com/school/oxfordsbs/.  |
| `page` | number |  | The page number to get.  |

## Details

This API retrieves paginated posts published by a LinkedIn company or school page. It requires the profile URL of the target organization and accepts an optional page number parameter. The response returns an array of post objects containing timestamps, IDs, URLs, and post text.

### Use cases

- Tracking corporate announcement history and product updates from specific companies.
- Monitoring brand messaging and executive quotes shared across competitor LinkedIn pages.
- Aggregating school or university news feeds into internal research portals.
- Building analytical pipelines that process historical LinkedIn post texts for sentiment and topic trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/linkedin-company-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.linkedin.com/company/google"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The LinkedIn company (/company/) or school (/school/) page URL, for example https://www.linkedin.com/school/oxfordsbs/. |
| `page` | number | No | The page number to get. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "datePublished": "2026-12-11T20:43:51.187Z",
      "id": "7537255854639611904",
      "text": "What does it take to go from a PhD to leading AI innovation at Google? At NeurIPS in Sydney, we sat down with Partha Ranganathan — VP & Engineering Fellow, G...",
      "url": "https://www.linkedin.com/posts/google_what-does-it-take-to-go-from-a-phd-to-leading-activity-7537255854639611904-vZP2"
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `posts` | List of post records retrieved for the requested company or school page. |
| `posts[].datePublished` | ISO 8601 UTC timestamp indicating when the post was published. |
| `posts[].id` | The unique numerical identifier assigned to the LinkedIn post as a string. |
| `posts[].text` | The full text content of the post update. |
| `posts[].url` | The direct web URL linking to the post on LinkedIn. |
| `success` | Boolean status flag indicating whether the request completed successfully. |

### Notes

- The `url` parameter accepts both LinkedIn company profiles (`/company/`) and school profiles (`/school/`).
- Pagination is controlled using the numeric `page` parameter to navigate beyond the initial batch of posts.
- To extract details from individual post links returned by this endpoint, use the [scrapecreators/linkedin-post](/apis/scrapecreators/linkedin-post) API.
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/linkedin-company-posts.json`](../../../catalog/models/scrapecreators/linkedin-company-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/linkedin-company-posts
