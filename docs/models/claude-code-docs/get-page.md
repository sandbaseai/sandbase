# Claude Code Docs Get Page API: pricing, parameters and code examples

`claude-code-docs/get-page` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read primary Claude Code documentation such as hooks, memory (CLAUDE.md), skills, settings, permissions, headless mode and authentication.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/get-page"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-code-docs/get-page', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-code-docs/get-page", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-code-docs/get-page", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-code-docs/get-page` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternatively a page URL, e.g. https://code.claude.com/docs/en/hooks#pretooluse-decision-control. Legacy docs.claude.com/en/docs/claude-code/... URLs are mapped to code.claude.com. Pattern: ^https?://.  |
| `path` | string |  | Page path such as `hooks`, `agent-sdk/overview` or `en/hooks.md#pretooluse`. A leading language segment and `.md` are accepted.  |
| `section` | string |  | Heading text or anchor of the section to return, e.g. `PreToolUse decision control` or `pretooluse-decision-control`.  |
| `language` | string |  | Docs language as it appears in page paths. Defaults to `en`.  |
| `max_chars` | number |  | Cut `content` to this many characters. The whole page or section is returned when omitted.  |

## Details

This API returns the Markdown content, heading outline, and metadata for an individual Claude Code documentation page. Requests require either a page path or a full documentation URL. You can optionally filter by section or limit the character length to read targeted parts of the page.

### Use cases

- Read reference guides for Claude Code features like hooks, permissions, and memory.
- Inspect the heading outline and anchors of a guide before requesting a specific topic.
- Fetch only a single subsection of a lengthy document using heading text or anchor IDs.
- Retrieve concise documentation previews into LLM context windows using character limits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/get-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"path": "hooks"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Docs language as it appears in page paths. Defaults to `en`. |
| `max_chars` | number | No | Cut `content` to this many characters. The whole page or section is returned when omitted. |
| `path` | string | No | Page path such as `hooks`, `agent-sdk/overview` or `en/hooks.md#pretooluse`. A leading language segment and `.md` are accepted. |
| `section` | string | No | Heading text or anchor of the section to return, e.g. `PreToolUse decision control` or `pretooluse-decision-control`. |
| `url` | string | No | Alternatively a page URL, e.g. https://code.claude.com/docs/en/hooks#pretooluse-decision-control. Legacy docs.claude.com/en/docs/claude-code/... URLs are mapped to code.claude.com. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "chars": 304481,
  "content": "# Hooks reference\n\n> Reference for Claude Code hook events, configuration schema, JSON input/output formats, exit codes, async hooks, HTTP hooks, prompt hook...",
  "description": "Reference for Claude Code hook events, configuration schema, JSON input/output formats, exit codes, async hooks, HTTP hooks, prompt hooks, and MCP tool hooks.",
  "language": "en",
  "markdown_url": "https://code.claude.com/docs/en/hooks.md",
  "observed_at_ms": 1797262543609,
  "outline": [
    {
      "anchor": "hook-lifecycle",
      "level": 2,
      "text": "Hook lifecycle"
    }
  ],
  "path": "hooks",
  "section": null,
  "title": "Hooks reference",
  "truncated": false,
  "url": "https://code.claude.com/docs/en/hooks"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` | The primary title of the documentation page. |
| `description` | A summary of the topics and scope covered on the page. |
| `content` | The Markdown body text of the page or requested section. |
| `chars` | Total character count of the text returned in content. |
| `truncated` | Boolean flag indicating whether the content was cut off by max_chars. |
| `outline[].text` | The heading text for a section in the page outline. |
| `outline[].anchor` | The slug used to link or navigate directly to the heading. |
| `outline[].level` | The heading hierarchy level as an integer, where 2 represents H2 and 3 represents H3. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the page snapshot was recorded. |

### Notes

- Supply the section parameter or append an anchor to the URL (e.g., #pretooluse) to isolate a single heading and its subsections.
- Set max_chars to inspect the page outline and description without returning the full Markdown body.
- Unknown page paths or nonexistent section anchors return a not_found error.
- To find valid page paths across the documentation, search or list pages with [claude-code-docs/list-pages](/apis/claude-code-docs/list-pages) or [claude-code-docs/search-docs](/apis/claude-code-docs/search-docs).
- Data comes from Claude Code Docs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/get-page.json`](../../../catalog/models/claude-code-docs/get-page.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/get-page
