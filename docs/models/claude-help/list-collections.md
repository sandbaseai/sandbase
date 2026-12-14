# Claude Help Center List Collections API: pricing, parameters and code examples

`claude-help/list-collections` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To see how the Claude Help Center is organized (Claude, Pro and Max plans, Team and Enterprise, Claude Code, API and Console, privacy and legal, and so on) and to get a `collection_id` for list_articles or…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/list-collections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/list-collections', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/list-collections", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/list-collections", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-help/list-collections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `locale` | string |  | Help center locale as it appears in URLs. Defaults to `en`.  |

## Details

This endpoint returns the top-level categories and collections from the Claude Help Center, including their titles, descriptions, identifiers, and article counts. It requires an optional `locale` parameter to retrieve category metadata for a specific language, which defaults to `en`. You can use the returned identifiers to drill down into specific article sets.

### Use cases

- Discover valid `collection_id` values to fetch category articles using the list-articles endpoint.
- Generate category-based navigation trees or directories for Claude support documentation.
- Monitor help center scope and growth by tracking changes in category `article_count` metrics.
- Identify category boundaries to scope search filters by subscription tier or administrative domain.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/list-collections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `locale` | string | No | Help center locale as it appears in URLs. Defaults to `en`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collections": [
    {
      "article_count": 97,
      "collection_id": "4078531",
      "description": "Get started with Claude across everyday conversations, projects, and files.",
      "name": "Claude",
      "slug": "claude",
      "url": "https://support.claude.com/en/collections/4078531-claude"
    }
  ],
  "count": 15,
  "locale": "en",
  "observed_at_ms": 1797168218464,
  "source_url": "https://support.claude.com/en/home.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `collections[]` | List of top-level help center collection objects. |
| `collections[].collection_id` | Unique numeric identifier for the collection, formatted as a string. |
| `collections[].name` | Display title of the help collection. |
| `collections[].description` | Plain text summary describing the topics covered within the collection. |
| `collections[].article_count` | Total integer count of articles published inside the collection. |
| `collections[].slug` | URL-safe text slug corresponding to the collection title. |
| `collections[].url` | Direct HTTP URL to the collection page on the Claude Help Center. |
| `count` | Total number of collections included in the response. |
| `locale` | Locale code applied to the request and response. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the collection list was captured. |

### Notes

- Pass a valid language code in the `locale` parameter (defaults to `en`) to retrieve localized collection names and descriptions.
- Collection IDs retrieved from `collections[].collection_id` can be used to filter or fetch article listings in [claude-help/list-articles](/apis/claude-help/list-articles) and [claude-help/search-articles](/apis/claude-help/search-articles).
- All top-level collections are returned in a single array; the endpoint does not require pagination.
- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/list-collections.json`](../../../catalog/models/claude-help/list-collections.json) · Store page: https://www.sandbase.ai/model/claude-help/list-collections
