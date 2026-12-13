# Claude Help Center List Articles API: pricing, parameters and code examples

`claude-help/list-articles` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To browse one area of the Claude Help Center, for example all Team and Enterprise plan articles or all Claude Code articles, before reading them with get_article.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/list-articles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/list-articles', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/list-articles", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/list-articles", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-help/list-articles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternatively a pasted collection URL, e.g. https://support.claude.com/en/collections/4078531-claude. Pattern: ^https?://.  |
| `limit` | number |  | Defaults to 100.  |
| `locale` | string |  | Locale to list. Defaults to the locale in the path or URL, else `en`.  |
| `offset` | number |  | Defaults to 0.  |
| `collection` | string |  | Collection id or path, e.g. `4078531`, `9387370-team-and-enterprise-plans` or `/en/collections/4078531-claude`.  |

## Details

This API returns all articles within a specified Claude Help Center collection, flattening subcollections in page order with section paths and breadcrumbs. It requires either a collection identifier or a collection URL in the request. Pagination is handled using limit and offset parameters.

### Use cases

- List all article metadata within a collection before downloading individual article contents.
- Map the full topic hierarchy and section breadcrumbs for a specific Claude documentation category.
- Export all articles in a localized collection by setting the locale parameter.
- Check for newly added articles across Claude Code or Team and Enterprise plan categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/list-articles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `collection` | string | No | Collection id or path, e.g. `4078531`, `9387370-team-and-enterprise-plans` or `/en/collections/4078531-claude`. |
| `limit` | number | No | Defaults to 100. |
| `locale` | string | No | Locale to list. Defaults to the locale in the path or URL, else `en`. |
| `offset` | number | No | Defaults to 0. |
| `url` | string | No | Alternatively a pasted collection URL, e.g. https://support.claude.com/en/collections/4078531-claude. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2d527617c351a6c5ef353e9f0cb40f5927f804210c7898caa979bced9de56ea2",
      "capability": "help-center/list_articles",
      "error": {
        "code": "missing_option",
        "message": "help-center/list_articles requires one of collection or url.",
        "status": 400
      },
      "feedbackRef": "a7QPiO7Y8MA",
      "feedbackToken": "v1.WyIyZDUyNzYxN2MzNTFhNmM1ZWYzNTNlOWYwY2I0MGY1OTI3ZjgwNDIxMGM3ODk4Y2FhOTc5YmNlZDlkZTU2ZWEyIiwic3VwcG9ydC1jbGF1ZGUtY29tIiwiaGVscC1jZW50ZXIvbGlzdF9hcnRpY2xlcy...",
      "provider": "support-claude-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing operation execution results or error details. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier string. |
| `alexandria[].capability` | The capability called by the request, such as help-center/list_articles. |
| `alexandria[].error.code` | Error code string returned when request parameters are invalid. |
| `alexandria[].error.message` | Human-readable description explaining the request error. |
| `alexandria[].error.status` | HTTP status code integer associated with the failure. |
| `alexandria[].provider` | Domain identifier string of the provider responding to the call. |

### Notes

- Requests must include either a `collection` (such as `4078531` or `/en/collections/4078531-claude`) or a `url` starting with `http://` or `https://`.
- Results support pagination via `limit` (defaults to 100) and `offset` (defaults to 0).
- Collection identifiers can be discovered in advance using [claude-help/list-collections](/apis/claude-help/list-collections).
- Individual article content can be fetched using [claude-help/get-article](/apis/claude-help/get-article) once article IDs are collected.
- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/list-articles.json`](../../../catalog/models/claude-help/list-articles.json) · Store page: https://www.sandbase.ai/model/claude-help/list-articles
