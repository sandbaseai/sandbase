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

This API retrieves a single Claude Help Center article in Markdown format along with structured metadata such as breadcrumbs, section outlines, and translations. It requires an article identifier, path, or full URL, and optionally accepts section filters, locale codes, and character limits.

### Use cases

- Display full Claude documentation articles with preserved GitHub-flavored Markdown tables inside internal developer portals.
- Fetch specific subheadings or policy limits, such as context window tables or billing terms, without retrieving the entire page.
- Retrieve translated versions of support articles across different supported locales.
- Integrate up-to-date Claude Team, Enterprise, and SSO administration guides into onboarding workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-help/get-article" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"path": "/en/articles/7996845-what-are-some-things-i-can-use-claude-for"}'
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
  "observed_at_ms": 1797262537654,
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

### Response fields

| Field | Meaning |
|---|---|
| `article_id` | The unique numeric identifier of the Help Center article as a string. |
| `title` | The title of the article. |
| `content` | The article body rendered as clean Markdown, preserving subheadings and tables. |
| `chars` | The character count of the returned Markdown content. |
| `truncated` | Boolean flag indicating whether the content was cut off by the `max_chars` parameter. |
| `locale` | The language code of the returned article content, such as `en`. |
| `available_locales[]` | List of language codes for which translations of this article exist. |
| `breadcrumbs[].name` | The display name of a collection in the article's navigation hierarchy. |
| `related_articles[].article_id` | The numeric ID string of a related support article. |
| `updated_at` | The timestamp indicating when the article was last modified, formatted in ISO 8601 UTC. |

### Notes

- You can specify an article using a path (`/en/articles/7996845`), a numeric ID (`7996845`), or a full URL (`https://support.claude.com/...`).
- Target specific article sections by setting `section` to a heading string or anchor ID, or by including the anchor (`#h_...`) directly in the `path` or `url` parameter.
- Use `max_chars` to truncate the returned Markdown body; when content is truncated, `truncated` is set to `true`.
- To discover article identifiers or search for specific topics, use [claude-help/search-articles](/apis/claude-help/search-articles) or [claude-help/list-articles](/apis/claude-help/list-articles).
- Data comes from Claude Help Center and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-help/get-article.json`](../../../catalog/models/claude-help/get-article.json) · Store page: https://www.sandbase.ai/model/claude-help/get-article
