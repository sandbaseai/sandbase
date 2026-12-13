# Claude Code Docs List Pages API: pricing, parameters and code examples

`claude-code-docs/list-pages` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To discover every Claude Code docs page, or the pages of one area such as Agent SDK, Plugins or Configuration, before reading them with get_page.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/list-pages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-code-docs/list-pages', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-code-docs/list-pages", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-code-docs/list-pages", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-code-docs/list-pages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive substring matched against title, path and description.  |
| `group` | string |  | Case-insensitive substring matched against navigation group names, e.g. `Agent SDK`.  |
| `limit` | number |  | Defaults to 100.  |
| `offset` | number |  | Defaults to 0.  |
| `language` | string |  | Docs language as it appears in page paths. Defaults to `en`.  |

## Details

The Claude Code docs page index (llms.txt) as records: title, page path, URL, Markdown URL, description and navigation group. Filter by `q` (title, path or description) and `group`; paginated with `limit`/`offset`.

### When to use

To discover every Claude Code docs page, or the pages of one area such as Agent SDK, Plugins or Configuration, before reading them with get_page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/list-pages" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group` | string | No | Case-insensitive substring matched against navigation group names, e.g. `Agent SDK`. |
| `language` | string | No | Docs language as it appears in page paths. Defaults to `en`. |
| `limit` | number | No | Defaults to 100. |
| `offset` | number | No | Defaults to 0. |
| `q` | string | No | Case-insensitive substring matched against title, path and description. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "language": "en",
  "next_offset": 100,
  "observed_at_ms": 1797167772461,
  "pages": [
    {
      "description": "Claude Code is an agentic coding tool that reads your codebase, edits files, runs commands, and integrates with your development tools. Available in your ter...",
      "group": "Getting started > Overview > Getting started",
      "group_path": [
        "Getting started"
      ],
      "markdown_url": "https://code.claude.com/docs/en/overview.md",
      "slug": "overview",
      "title": "Overview",
      "url": "https://code.claude.com/docs/en/overview"
    }
  ],
  "query": {
    "group": null,
    "limit": 100,
    "offset": 0,
    "q": null
  },
  "source_url": "https://code.claude.com/docs/llms.txt",
  "total_count": 228
}
```

### Notes

- Data comes from Claude Code Docs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/list-pages.json`](../../../catalog/models/claude-code-docs/list-pages.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/list-pages
