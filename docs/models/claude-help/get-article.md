# Claude Help Center Get Article API: pricing, parameters and code examples

`claude-help/get-article` · data API · Claude Help Center · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read a Claude Help Center article: plan and billing rules, usage and length limits, account and data controls, Team and Enterprise administration, SSO and SCIM, Claude Code and connectors setup, release notes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "article_id": "7996845",
  "available_locales": [
    "en"
  ],
  "breadcrumbs": [
    {
      "collection_id": "4078531",
      "name": "Claude",
      "url": "https://support.claude.com/en/collections/4078531-claude"
    }
  ],
  "chars": 1323,
  "collection_id": "9811058",
  "content": "# What are some things I can use Claude for?\n\nYou can use Claude to:\n\n- **Write across different formats and styles.** Claude can help you draft everything f...",
  "description": null,
  "locale": "en",
  "markdown_url": "https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for.md",
  "observed_at_ms": 1792694082321,
  "outline": [],
  "related_articles": [
    {
      "article_id": "10065434",
      "title": "Use dictation on Claude Mobile",
      "url": "https://support.claude.com/en/articles/10065434-use-dictation-on-claude-mobile"
    }
  ],
  "section": null,
  "title": "What are some things I can use Claude for?",
  "truncated": false,
  "updated_at": "2026-03-16T21:18:04Z",
  "url": "https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for"
}
```

### Notes

- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/get-article.json`](../../../catalog/models/claude-help/get-article.json) · Store page: https://www.sandbase.ai/model/claude-help/get-article
