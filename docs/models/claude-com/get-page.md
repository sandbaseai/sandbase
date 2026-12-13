# Claude.com Get Page API: pricing, parameters and code examples

`claude-com/get-page` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To read a claude.com page an agent was given or found: a customer story, an announcement article, a product page such as /product/claude-code, a solutions page, or a claude.com help docs page (connectors, plugins,…

## Pricing

- **$0.01 per call** (USD)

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

Retrieves the content of any public claude.com page formatted as clean Markdown along with page metadata and a heading outline. Requests require either a full claude.com URL or a relative site path, with optional parameters to target specific heading sections or truncate character counts.

### Use cases

- Read the full Markdown content and metadata of a specific customer case study.
- Extract specific subheadings from documentation pages like connector guides or API overviews.
- Inspect product announcements and resource guides discovered via [claude-com/search-resources](/apis/claude-com/search-resources).
- Load complete profile details for a specific marketplace connector using its page slug.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "dd41b3b06c0df3b633880147c3ef963a2ce8fb53819a43bf2181465636732319",
      "capability": "product-website/get_page",
      "error": {
        "code": "missing_option",
        "message": "product-website/get_page requires one of url or path.",
        "status": 400
      },
      "feedbackRef": "aBcJngrDX2t",
      "feedbackToken": "v1.WyJkZDQxYjNiMDZjMGRmM2I2MzM4ODAxNDdjM2VmOTYzYTJjZThmYjUzODE5YTQzYmYyMTgxNDY1NjM2NzMyMzE5IiwiY2xhdWRlLWNvbSIsInByb2R1Y3Qtd2Vic2l0ZS9nZXRfcGFnZSIsMTc5NzE2Nz...",
      "provider": "claude-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of capability execution results and metadata records returned by the service. |
| `alexandria[].alexandriaId` | A unique hex-encoded string identifying the execution trace for the request. |
| `alexandria[].capability` | The specific internal provider operation executed, such as product-website/get_page. |
| `alexandria[].provider` | The provider identifier for the source website, here claude-com. |
| `alexandria[].error` | An error object present when the operation fails or required inputs are omitted. |
| `alexandria[].error.code` | A machine-readable string code indicating the specific error type, such as missing_option. |
| `alexandria[].error.message` | A human-readable description explaining why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 400. |
| `alexandria[].feedbackToken` | An encoded token string used to report feedback or reference execution state. |

### Notes

- Requests must supply either `url` or `path`; sending an empty request results in a 400 `missing_option` error.
- URLs must use the HTTP or HTTPS protocol and point strictly to claude.com; hosts like claude.ai are rejected.
- Provide `section` using either plain heading text or an anchor slug to isolate a specific subtree, and use `max_chars` to truncate text output.
- For structured pricing data instead of raw Markdown, use [claude-com/get-pricing](/apis/claude-com/get-pricing).
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/get-page.json`](../../../catalog/models/claude-com/get-page.json) · Store page: https://www.sandbase.ai/model/claude-com/get-page
