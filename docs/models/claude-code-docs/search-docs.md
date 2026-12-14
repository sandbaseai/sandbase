# Claude Code Docs Search Docs API: pricing, parameters and code examples

`claude-code-docs/search-docs` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find which Claude Code docs page and section covers a topic (hooks, permissions, settings, headless mode, authentication, the Agent SDK).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API searches the official Claude Code documentation and returns semantically ranked sections matching a search term. It accepts a required search query alongside optional parameters for language code, result limits, and snippet character caps. Each result includes the section title, web and markdown URLs, page path, anchor, and an excerpted text snippet.

### Use cases

- Find the exact documentation page and anchor describing a specific hook like PreToolUse.
- Identify configuration guidelines and error explanations related to managed permission settings.
- Retrieve text snippets and links explaining how to implement auto-approval in the Agent SDK.
- Look up page paths and anchor tags to fetch full page sections using the get-page endpoint.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "language": "en",
  "observed_at_ms": 1797167774088,
  "query": "PreToolUse permission decision",
  "results": [
    {
      "anchor": "pretooluse-decision-control",
      "language": "en",
      "markdown_url": "https://code.claude.com/docs/en/hooks.md",
      "page": "en/hooks",
      "path": "hooks",
      "rank": 1,
      "snippet": "#### PreToolUse decision control\n\n`PreToolUse` hooks can control whether a tool call proceeds. Unlike other hooks that use a top-level `decision` field, PreT...",
      "snippet_chars": 8190,
      "snippet_truncated": true,
      "title": "PreToolUse decision control",
      "url": "https://code.claude.com/docs/en/hooks#pretooluse-decision-control"
    }
  ],
  "source_url": "https://code.claude.com/docs/mcp"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of search results returned in the response array. |
| `language` | The language code applied to the search results, such as 'en'. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the search query was executed. |
| `query` | The search query string submitted in the request. |
| `results[].anchor` | The HTML anchor fragment for the specific heading within the page. |
| `results[].path` | The relative file path of the documentation page, excluding the language prefix. |
| `results[].rank` | The 1-based semantic relevance rank of the search result. |
| `results[].snippet` | A Markdown excerpt extracted from the matching documentation section. |
| `results[].snippet_truncated` | A boolean indicating whether the returned snippet was truncated to meet character length caps. |
| `results[].url` | The full HTTP URL pointing directly to the anchored section in the live documentation. |

### Notes

- The 'limit' parameter accepts values from 1 to 10; requests cannot return more than 10 results per query.
- Search operates semantically and may return loosely related hits for unconventional or ambiguous queries.
- To retrieve the complete text of a match, pass the returned 'path' and 'anchor' to [claude-code-docs/get-page](/apis/claude-code-docs/get-page).
- Data comes from Claude Code Docs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/search-docs.json`](../../../catalog/models/claude-code-docs/search-docs.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/search-docs
