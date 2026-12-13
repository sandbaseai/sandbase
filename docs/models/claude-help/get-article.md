# Claude Help Center Get Article API: pricing, parameters and code examples

`claude-help/get-article` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To read a Claude Help Center article: plan and billing rules, usage and length limits, account and data controls, Team and Enterprise administration, SSO and SCIM, Claude Code and connectors setup, release notes.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-help/get-article"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-help/get-article', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-help/get-article", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-help/get-article", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-help/get-article` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternatively a pasted article URL, e.g. https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work#h_bb9afa0941. Pattern: ^https?://.  |
| `path` | string |  | Article path or id, e.g. `/en/articles/7996845-what-are-some-things-i-can-use-claude-for`, `7996845` or `ja/articles/11647753#h_bb9afa0941`.  |
| `locale` | string |  | Locale to read. Defaults to the locale in the path or URL, else `en`.  |
| `section` | string |  | Heading text or anchor of the section to return, e.g. `What are length limits?` or `h_bb9afa0941`.  |
| `max_chars` | number |  | Cut `content` to this many characters. The whole article or section is returned when omitted.  |

## Details

One Claude Help Center article as clean Markdown (the Markdown twin Intercom posts at the article URL plus `.md`) with metadata from the article's JSON twin: title, description, last-updated time, collection breadcrumb, an outline of headings with their page anchors, related articles and the locales it is translated into. Tables (plan limits, context windows, model availability) are kept as compact GitHub-flavored Markdown tables. `section` (heading text or `h_...` anchor) returns only that heading and its subsections; `max_chars` cuts the content. Accepts an article path, id or pasted URL in any of the 12 locales; an anchor in the URL selects that section. Unknown articles and sections are `not_found`.

### When to use

To read a Claude Help Center article: plan and billing rules, usage and length limits, account and data controls, Team and Enterprise administration, SSO and SCIM, Claude Code and connectors setup, release notes. Use `locale` to read the same article in another language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/get-article" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `locale` | string | No | Locale to read. Defaults to the locale in the path or URL, else `en`. |
| `max_chars` | number | No | Cut `content` to this many characters. The whole article or section is returned when omitted. |
| `path` | string | No | Article path or id, e.g. `/en/articles/7996845-what-are-some-things-i-can-use-claude-for`, `7996845` or `ja/articles/11647753#h_bb9afa0941`. |
| `section` | string | No | Heading text or anchor of the section to return, e.g. `What are length limits?` or `h_bb9afa0941`. |
| `url` | string | No | Alternatively a pasted article URL, e.g. https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work#h_bb9afa0941. Pattern: ^https?://. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8b0396edd4bfab7a201f00bf5ba2d7a3d044bbd20bdde43dfe4b1e31d50f088a",
      "capability": "help-center/get_article",
      "error": {
        "code": "missing_option",
        "message": "help-center/get_article requires one of path or url.",
        "status": 400
      },
      "feedbackRef": "aTo0Ke-lGwt",
      "feedbackToken": "v1.WyI4YjAzOTZlZGQ0YmZhYjdhMjAxZjAwYmY1YmEyZDdhM2QwNDRiYmQyMGJkZGU0M2RmZTRiMWUzMWQ1MGYwODhhIiwic3VwcG9ydC1jbGF1ZGUtY29tIiwiaGVscC1jZW50ZXIvZ2V0X2FydGljbGUiLD...",
      "provider": "support-claude-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Claude Help Center through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/get-article.json`](../../../catalog/models/claude-help/get-article.json) · Store page: https://www.sandbase.ai/model/claude-help/get-article
