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

This API retrieves a single Claude Code documentation page rendered as clean Markdown, including its title, description, content, and an outline of headings with anchors. It requires either a page path (such as `hooks` or `agent-sdk/overview`) or a full docs URL to specify the target document. You can also specify an optional section name or character limit to retrieve targeted portions of a page.

### Use cases

- Fetch hook and lifecycle documentation to configure pre-tool execution rules in Claude Code.
- Retrieve CLAUDE.md memory guidelines and format specifications to set up project-level assistant instructions.
- Read the headless mode and authentication documentation to automate agent workflows in CI/CD environments.
- Inspect page heading outlines using a small character limit before requesting specific section content.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing response objects or execution statuses for the documentation request. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request operation. |
| `alexandria[].capability` | The specific internal capability or tool invoked, such as `developer-documentation/get_page`. |
| `alexandria[].error` | Object containing error details if the request failed or was missing required parameters. |
| `alexandria[].error.code` | Short machine-readable error code describing the failure reason, such as `missing_option`. |
| `alexandria[].error.message` | Human-readable explanation of the validation or execution error. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Short alphanumeric reference string for the operation feedback log. |
| `alexandria[].provider` | Identifier of the documentation domain or service provider, such as `code-claude-com`. |

### Notes

- You must supply at least one of `path` or `url` in your request; omitting both returns a 400 `missing_option` error.
- You can target a specific heading using the `section` parameter or by appending an anchor tag directly to the `path` or `url`.
- To find valid paths and pages before calling this endpoint, inspect available documents with [claude-code-docs/list-pages](/apis/claude-code-docs/list-pages) or search text with [claude-code-docs/search-docs](/apis/claude-code-docs/search-docs).
- Data comes from Claude Code Docs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-code-docs/get-page.json`](../../../catalog/models/claude-code-docs/get-page.json) · Store page: https://www.sandbase.ai/model/claude-code-docs/get-page
