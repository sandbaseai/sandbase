# Claude.com Get Page API: pricing, parameters and code examples

`claude-com/get-page` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read a claude.com page an agent was given or found: a customer story, an announcement article, a product page such as /product/claude-code, a solutions page, or a claude.com help docs page (connectors, plugins,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/get-page"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/get-page', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-com/get-page", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-com/get-page", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-com/get-page` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A claude.com URL, e.g. https://claude.com/customers/adalat-ai or https://claude.com/docs/connectors/directory. A `#anchor` selects that section. claude.ai and other hosts are refused. Pattern: ^https?://.  |
| `path` | string |  | A claude.com path instead of `url`, e.g. `/pricing`, `resources/articles/1m-context` or `docs/connectors/mcp-tunnels/overview` (search_docs returns these).  |
| `section` | string |  | Heading text or anchor whose subtree to return, e.g. `API pricing` or `api-pricing`.  |
| `max_chars` | number |  | Cut `content` to this many characters; the full text is returned when omitted.  |

## Details

Any public claude.com page as clean Markdown: product, solution, feature and pricing pages, resources articles and guides, customer stories, marketplace connector and plugin pages, event and program pages (/code-with-claude, /programs/startups), localized copies (/de/..., /ja/...), and the claude.com help docs under /docs (read from their Markdown twins). Returns the title, meta description, publication date (articles), page facts (article category, product, date and reading time; customer industry, size, product and location; connector maker), an outline of headings (level, text, anchor) and the content. Pass `section` (heading text or anchor, case-insensitive) for one heading's subtree and `max_chars` to cap the content. Unknown pages, pages that redirect off claude.com (unknown paths redirect to claude.ai) and unknown sections are `not_found`.

### When to use

To read a claude.com page an agent was given or found: a customer story, an announcement article, a product page such as /product/claude-code, a solutions page, or a claude.com help docs page (connectors, plugins, skills, Claude Tag, Claude Science, government). Also reads one marketplace entry's full page (/marketplace/connectors/{slug}). For structured prices use get_pricing; for lists use search_resources, list_customers and list_marketplace.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/get-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `max_chars` | number | No | Cut `content` to this many characters; the full text is returned when omitted. |
| `path` | string | No | A claude.com path instead of `url`, e.g. `/pricing`, `resources/articles/1m-context` or `docs/connectors/mcp-tunnels/overview` (search_docs returns these). |
| `section` | string | No | Heading text or anchor whose subtree to return, e.g. `API pricing` or `api-pricing`. |
| `url` | string | No | A claude.com URL, e.g. https://claude.com/customers/adalat-ai or https://claude.com/docs/connectors/directory. A `#anchor` selects that section. claude.ai and other hosts are refused. Pattern: ^https?://. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "chars": 3627,
  "content": "# Claude Sonnet 4 now supports 1M tokens of context\n\n***Update:** Now available on Google Cloud's Vertex AI (Aug 26, 2025)*\n\nClaude Sonnet 4 now supports up ...",
  "description": "Claude Sonnet 4 now supports up to 1 million tokens of context—a 5x increase that lets you process entire codebases, synthesize extensive document sets, and ...",
  "facts": [
    {
      "label": "Category",
      "value": "Announcements"
    }
  ],
  "kind": "article",
  "markdown_url": null,
  "observed_at_ms": 1792694709524,
  "outline": [
    {
      "anchor": "longer-context-more-use-cases",
      "level": 3,
      "text": "Longer context, more use cases"
    }
  ],
  "path": "resources/articles/1m-context",
  "published_date": "2025-08-12",
  "section": null,
  "title": "Claude Sonnet 4 now supports 1M tokens of context",
  "truncated": true,
  "url": "https://claude.com/resources/articles/1m-context"
}
```

### Notes

- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/get-page.json`](../../../catalog/models/claude-com/get-page.json) · Store page: https://www.sandbase.ai/model/claude-com/get-page
