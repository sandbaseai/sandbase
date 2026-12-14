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

This API retrieves public claude.com web pages converted into clean Markdown along with page metadata, heading outlines, and extracted facts. Requests accept either a relative page `path` or a full `url`, with optional parameters to target a specific `section` or truncate the body using `max_chars`.

### Use cases

- Reading the full Markdown text and instructions of a documentation guide or connector page.
- Extracting metadata, industry facts, and story text from a customer case study page.
- Fetching a single isolated section of a product page using a heading text or anchor tag.
- Retrieving published articles and announcements for content indexing or summarization.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/get-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"path": "docs/connectors/mcp-tunnels/overview"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "chars": 306,
  "content": "# MCP tunnels\n\n> MCP tunnels connect Claude to MCP servers inside your private network. The documentation has moved to the Claude Platform docs.\n\nThe MCP tun...",
  "description": "MCP tunnels connect Claude to MCP servers inside your private network. The documentation has moved to the Claude Platform docs.",
  "facts": [],
  "kind": "docs",
  "markdown_url": "https://claude.com/docs/connectors/mcp-tunnels/overview.md",
  "observed_at_ms": 1797262597843,
  "outline": [],
  "path": "docs/connectors/mcp-tunnels/overview",
  "published_date": null,
  "section": null,
  "title": "MCP tunnels",
  "truncated": false,
  "url": "https://claude.com/docs/connectors/mcp-tunnels/overview"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The title of the page. |
| `description` | The meta description of the page. |
| `kind` | The page classification, such as `docs`. |
| `content` | The text body of the page or requested section formatted as Markdown. |
| `chars` | The character count of the returned Markdown content. |
| `truncated` | Whether the content was shortened to meet the `max_chars` limit. |
| `outline` | A list of section headings containing each heading's level, text, and anchor ID. |
| `facts` | A list of extracted page properties, such as category, reading time, industry, or partner maker. |
| `observed_at_ms` | Unix timestamp in milliseconds when the page snapshot was recorded. |
| `url` | The canonical URL of the retrieved claude.com page. |

### Notes

- Provide either `path` (such as `docs/connectors/mcp-tunnels/overview`) or `url`; URLs outside the `claude.com` domain are rejected.
- You can isolate a single heading and its subsections by passing `section` as plain heading text or an anchor slug, or by appending `#anchor` to `url`.
- Requests return `not_found` if the page does not exist, redirects off claude.com, or contains an invalid section.
- To locate relevant doc paths prior to retrieval, use [claude-com/search-docs](/apis/claude-com/search-docs), or use [claude-com/get-pricing](/apis/claude-com/get-pricing) for structured pricing models.
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/get-page.json`](../../../catalog/models/claude-com/get-page.json) · Store page: https://www.sandbase.ai/model/claude-com/get-page
