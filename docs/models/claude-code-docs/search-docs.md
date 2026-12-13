# Claude Code Docs Search Docs API: pricing, parameters and code examples

`claude-code-docs/search-docs` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find which Claude Code docs page and section covers a topic (hooks, permissions, settings, headless mode, authentication, the Agent SDK).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/search-docs", "query": "PreToolUse permission decision"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-code-docs/search-docs', {'query': 'PreToolUse permission decision'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-code-docs/search-docs", {
  "query": "PreToolUse permission decision"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-code-docs/search-docs", sandbase.Params{
	"query": "PreToolUse permission decision",
})
```

Same call via the path form: `POST /v1/api/claude-code-docs/search-docs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum hits, 1-10 (the server returns at most 10). Defaults to 10.  |
| `query` | string | yes | Search text, e.g. `PreToolUse permission decision`.  |
| `language` | string |  | Docs language as it appears in page paths. Defaults to `en`.  |
| `max_snippet_chars` | number |  | Cut each snippet to this many characters. Defaults to 1500.  |

## Details

Search the official Claude Code docs through Anthropic's public Mintlify docs MCP server (`search_claude_code_docs`). Returns ranked hits in the vendor's order with title, URL, page path, section anchor and a Markdown snippet. The search is semantic, so it can return loosely related hits for unusual queries.

### When to use

To find which Claude Code docs page and section covers a topic (hooks, permissions, settings, headless mode, authentication, the Agent SDK). Pass a hit's `path` and `anchor` to get_page as `path` and `section` for the full section.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/search-docs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "PreToolUse permission decision"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Docs language as it appears in page paths. Defaults to `en`. |
| `limit` | number | No | Maximum hits, 1-10 (the server returns at most 10). Defaults to 10. |
| `max_snippet_chars` | number | No | Cut each snippet to this many characters. Defaults to 1500. |
| `query` | string | Yes | Search text, e.g. `PreToolUse permission decision`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "language": "en",
  "observed_at_ms": 1792515875897,
  "query": "PreToolUse hook permission decision",
  "results": [
    {
      "anchor": "pretooluse-decision-control",
      "language": "en",
      "markdown_url": "https://code.claude.com/docs/en/hooks.md",
      "page": "en/hooks",
      "path": "hooks",
      "rank": 1,
      "snippet": "#### PreToolUse decision control\n\n`PreToolUse` hooks can control whether a tool call proceeds. Unlike other hooks that use a top-level `decision` field, PreT...",
      "snippet_chars": 5987,
      "snippet_truncated": true,
      "title": "PreToolUse decision control",
      "url": "https://code.claude.com/docs/en/hooks#pretooluse-decision-control"
    }
  ],
  "source_url": "https://code.claude.com/docs/mcp"
}
```

### Notes

- Data comes from Claude Code Docs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/search-docs.json`](../../../catalog/models/claude-code-docs/search-docs.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/search-docs
