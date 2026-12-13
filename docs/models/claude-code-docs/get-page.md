# Claude Code Docs Get Page API: pricing, parameters and code examples

`claude-code-docs/get-page` · data API · Claude Code Docs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To read primary Claude Code documentation such as hooks, memory (CLAUDE.md), skills, settings, permissions, headless mode and authentication.

## Pricing

- **$0.01 per call** (USD)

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

One Claude Code docs page as clean Markdown (GET /docs/{language}/{path}.md, the docs' agent-facing rendering) with title, description, an outline of headings with anchors, and the content. `section` (heading text or anchor, case-insensitive) returns only that heading and its subsections. Accepts a page path or a docs URL; an anchor in the URL selects that section. Unknown pages and sections are `not_found`.

### When to use

To read primary Claude Code documentation such as hooks, memory (CLAUDE.md), skills, settings, permissions, headless mode and authentication. Call without `section` (with a small `max_chars`) to see the outline, then fetch the section you need.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-code-docs/get-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "cd2080b209ea5acbcaabb3e5fa1f5645792f3d75631fd8326af53d71b33c06b3",
      "capability": "developer-documentation/get_page",
      "error": {
        "code": "missing_option",
        "message": "developer-documentation/get_page requires one of path or url.",
        "status": 400
      },
      "feedbackRef": "agv6dLcF9hR",
      "feedbackToken": "v1.WyJjZDIwODBiMjA5ZWE1YWNiY2FhYmIzZTVmYTFmNTY0NTc5MmYzZDc1NjMxZmQ4MzI2YWY1M2Q3MWIzM2MwNmIzIiwiY29kZS1jbGF1ZGUtY29tIiwiZGV2ZWxvcGVyLWRvY3VtZW50YXRpb24vZ2V0X3...",
      "provider": "code-claude-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Claude Code Docs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/get-page.json`](../../../catalog/models/claude-code-docs/get-page.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/get-page
