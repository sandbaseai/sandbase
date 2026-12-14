# Claude.com Search Docs API: pricing, parameters and code examples

`claude-com/search-docs` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find which claude.com help page covers a claude.ai feature or admin task, then read it with get_page using the hit's `path` and `anchor` as `path` and `section`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Claude.com Search Docs API performs semantic searches across Claude.com help and product documentation, returning ranked page matches with relevant text snippets. It accepts a search query along with optional parameters to limit the result count and snippet character lengths.

### Use cases

- Locate documentation pages explaining how to configure MCP tunnels and custom connectors.
- Find relevant section paths and anchors to fetch full document text using the Claude.com Get Page API.
- Identify help articles covering enterprise administration tasks and organization plugin sharing.
- Search Claude.ai feature guides for Claude Tag, Claude Science, Cowork, and Office agents.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "observed_at_ms": 1797167762449,
  "query": "MCP tunnels",
  "results": [
    {
      "anchor": null,
      "markdown_url": "https://claude.com/docs/connectors/mcp-tunnels/overview.md",
      "path": "docs/connectors/mcp-tunnels/overview",
      "rank": 1,
      "snippet": "MCP tunnels\nMCP tunnels connect Claude to MCP servers inside your private network. The documentation has moved to the Claude Platform docs.",
      "snippet_chars": 139,
      "snippet_truncated": false,
      "title": "MCP tunnels",
      "url": "https://claude.com/docs/connectors/mcp-tunnels/overview"
    }
  ],
  "source_url": "https://claude.com/docs/mcp"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of search results returned in the response array. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the search query was executed. |
| `query` | The search string submitted in the request. |
| `source_url` | The base documentation URL where the search was directed. |
| `results[].rank` | The 1-based relevance rank of the search result. |
| `results[].title` | The title of the documentation page or matched section. |
| `results[].path` | The relative path to the documentation page, usable directly as a page identifier. |
| `results[].anchor` | The section fragment identifier on the page, or null if the hit matches the top level. |
| `results[].snippet` | The Markdown snippet extracted from the matching section. |
| `results[].snippet_truncated` | A boolean indicating whether the snippet was cut short by the character limit. |

### Notes

- The `limit` parameter is capped between 1 and 10 results per request, defaulting to 10.
- Searches use semantic matching, meaning queries may return broadly relevant results rather than exact keyword matches.
- Coverage is restricted to Claude.com help documentation; code.claude.com and platform.claude.com are separate sources.
- Use the returned `results[].path` and `results[].anchor` values to fetch complete document contents via [claude-com/get-page](/apis/claude-com/get-page).
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/search-docs.json`](../../../catalog/models/claude-com/search-docs.json) · Store page: https://www.sandbase.ai/model/claude-com/search-docs
