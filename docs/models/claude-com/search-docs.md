# Claude.com Search Docs API: pricing, parameters and code examples

`claude-com/search-docs` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find which claude.com help page covers a claude.ai feature or admin task, then read it with get_page using the hit's `path` and `anchor` as `path` and `section`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/search-docs", "query": "MCP tunnels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/search-docs', {'query': 'MCP tunnels'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-com/search-docs", {
  "query": "MCP tunnels"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-com/search-docs", sandbase.Params{
	"query": "MCP tunnels",
})
```

Same call via the path form: `POST /v1/api/claude-com/search-docs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum hits, 1-10 (the server returns at most 10). Defaults to 10.  |
| `query` | string | yes | Search text, e.g. `MCP tunnels` or `share a plugin with my organization`.  |
| `max_snippet_chars` | number |  | Cut each snippet to this many characters. Defaults to 1500.  |

## Details

Search the claude.com help docs (Claude.ai Documentation: connectors and the Connectors Directory, MCP tunnels, plugins, skills, Claude Tag, Claude Science, Cowork, Office agents, government and third-party deployments) through Anthropic's public Mintlify docs MCP server. Returns ranked hits in the vendor's order with title, URL, page path, section anchor and a Markdown snippet. The search is semantic, so unusual queries can return loosely related hits. Claude Code docs (code.claude.com) and Claude Platform API docs (platform.claude.com) are separate sources.

### When to use

To find which claude.com help page covers a claude.ai feature or admin task, then read it with get_page using the hit's `path` and `anchor` as `path` and `section`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/search-docs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "MCP tunnels"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Maximum hits, 1-10 (the server returns at most 10). Defaults to 10. |
| `max_snippet_chars` | number | No | Cut each snippet to this many characters. Defaults to 1500. |
| `query` | string | Yes | Search text, e.g. `MCP tunnels` or `share a plugin with my organization`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "observed_at_ms": 1792694709770,
  "query": "MCP tunnels",
  "results": [
    {
      "anchor": null,
      "markdown_url": "https://claude.com/docs/connectors/mcp-tunnels/overview.md",
      "path": "docs/connectors/mcp-tunnels/overview",
      "rank": 1,
      "snippet": "## Decide when to use an MCP tunnel\n\nUse a tunnel when the MCP server your organization wants to reach from Claude is only reachable inside your network, and...",
      "snippet_chars": 561,
      "snippet_truncated": true,
      "title": "MCP tunnels",
      "url": "https://claude.com/docs/connectors/mcp-tunnels/overview"
    }
  ],
  "source_url": "https://claude.com/docs/mcp"
}
```

### Notes

- Data comes from Claude.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/search-docs.json`](../../../catalog/models/claude-com/search-docs.json) · Store page: https://www.sandbase.ai/model/claude-com/search-docs
