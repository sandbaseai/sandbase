# Claude Help Center List Articles API: pricing, parameters and code examples

`claude-help/list-articles` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To browse one area of the Claude Help Center, for example all Team and Enterprise plan articles or all Claude Code articles, before reading them with get_article.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/list-articles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/list-articles', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/list-articles", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/list-articles", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-help/list-articles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternatively a pasted collection URL, e.g. https://support.claude.com/en/collections/4078531-claude. Pattern: ^https?://.  |
| `limit` | number |  | Defaults to 100.  |
| `locale` | string |  | Locale to list. Defaults to the locale in the path or URL, else `en`.  |
| `offset` | number |  | Defaults to 0.  |
| `collection` | string |  | Collection id or path, e.g. `4078531`, `9387370-team-and-enterprise-plans` or `/en/collections/4078531-claude`.  |

## Details

Returns a flat list of articles belonging to a specified Claude Help Center collection, including its subcollections and section paths. The request requires identifying the collection via an ID, path slug, or direct URL, and supports optional pagination and locale parameters.

### Use cases

- Discover all article URLs and IDs under a specific category before fetching full content with get-article.
- Map the organizational structure and subcollection hierarchies within a primary Help Center section.
- Audit article titles, sections, and last-updated timestamps for documentation maintenance.
- Export category-specific documentation indexes for offline reference or internal knowledge bases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/list-articles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"collection": "4078531"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `collection` | string | No | Collection id or path, e.g. `4078531`, `9387370-team-and-enterprise-plans` or `/en/collections/4078531-claude`. |
| `limit` | number | No | Defaults to 100. |
| `locale` | string | No | Locale to list. Defaults to the locale in the path or URL, else `en`. |
| `offset` | number | No | Defaults to 0. |
| `url` | string | No | Alternatively a pasted collection URL, e.g. https://support.claude.com/en/collections/4078531-claude. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "articles": [
    {
      "article_id": "8114491",
      "collection_id": "9811058",
      "section": "Get started with Claude",
      "section_path": [
        "Get started with Claude"
      ],
      "summary": null,
      "title": "Get started with Claude",
      "updated_at": "2026-12-01T19:44:36Z",
      "url": "https://support.claude.com/en/articles/8114491-get-started-with-claude"
    }
  ],
  "collection": {
    "article_count": 97,
    "breadcrumbs": [],
    "collection_id": "4078531",
    "description": "Get started with Claude across everyday conversations, projects, and files.",
    "name": "Claude",
    "slug": "claude",
    "url": "https://support.claude.com/en/collections/4078531-claude"
  },
  "count": 97,
  "locale": "en",
  "next_offset": null,
  "observed_at_ms": 1797262537174,
  "query": {
    "limit": 100,
    "offset": 0
  },
  "source_url": "https://support.claude.com/en/collections/4078531-claude.json",
  "subcollections": [
    {
      "article_count": 8,
      "collection_id": "9811058",
      "description": null,
      "name": "Get started with Claude",
      "parent_collection_id": "4078531",
      "slug": "get-started-with-claude",
      "url": "https://support.claude.com/en/collections/9811058-get-started-with-claude"
    }
  ],
  "total_count": 97
}
```

### Response fields

| Field | Meaning |
|---|---|
| `articles[].article_id` | Unique numeric string identifier for the help article. |
| `articles[].title` | Title of the article. |
| `articles[].section_path[]` | Ordered list of hierarchical section and subcollection names leading to the article. |
| `articles[].updated_at` | Timestamp indicating when the article was last updated, in ISO 8601 format. |
| `collection.article_count` | Total number of articles contained within this collection and its subcollections. |
| `subcollections[].collection_id` | Unique numeric string identifier for a nested subcollection. |
| `next_offset` | Offset integer to supply for the next page of results, or null if no further pages exist. |
| `total_count` | Total count of articles matching the collection query across all pages. |

### Notes

- Collections can be specified using a numeric ID like `4078531`, a path slug like `9387370-team-and-enterprise-plans`, or a full URL.
- Pagination is controlled using `limit` (defaults to 100) and `offset` (defaults to 0); use `next_offset` to step through multi-page results.
- Retrieve the full body and metadata of any discovered article using [claude-help/get-article](/apis/claude-help/get-article).
- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/list-articles.json`](../../../catalog/models/claude-help/list-articles.json) · Store page: https://www.sandbase.ai/model/claude-help/list-articles
