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

Every article in one Claude Help Center collection (GET /{locale}/collections/{id}.json, the collection page's JSON twin), subcollections flattened in page order with each article's section path, plus the collection's breadcrumb and subcollections. Paginated with `limit`/`offset`.

### When to use

To browse one area of the Claude Help Center, for example all Team and Enterprise plan articles or all Claude Code articles, before reading them with get_article.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/list-articles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "articles": [
    {
      "article_id": "12138966",
      "collection_id": "4078531",
      "section": null,
      "section_path": [],
      "summary": null,
      "title": "Release notes",
      "updated_at": "2026-10-21T19:10:59Z",
      "url": "https://support.claude.com/en/articles/12138966-release-notes"
    }
  ],
  "collection": {
    "article_count": 85,
    "breadcrumbs": [],
    "collection_id": "4078531",
    "description": "Get started with Claude across everyday conversations, projects, and files.",
    "name": "Claude",
    "slug": "claude",
    "url": "https://support.claude.com/en/collections/4078531-claude"
  },
  "count": 20,
  "locale": "en",
  "next_offset": 20,
  "observed_at_ms": 1792694082328,
  "query": {
    "limit": 20,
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
  "total_count": 85
}
```

### Notes

- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/list-articles.json`](../../../catalog/models/claude-help/list-articles.json) · Store page: https://www.sandbase.ai/model/claude-help/list-articles
