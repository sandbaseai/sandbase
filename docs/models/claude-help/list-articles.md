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

Every article in one Claude Help Center collection (GET /{locale}/collections/{id}.json, the collection page's JSON twin), subcollections flattened in page order with each article's section path, plus the collection's breadcrumb and subcollections. Paginated with `limit`/`offset`.

### When to use

To browse one area of the Claude Help Center, for example all Team and Enterprise plan articles or all Claude Code articles, before reading them with get_article.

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

### Notes

- Data comes from Claude Help Center through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/list-articles.json`](../../../catalog/models/claude-help/list-articles.json) · Store page: https://www.sandbase.ai/model/claude-help/list-articles
