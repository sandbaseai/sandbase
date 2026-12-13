# Claude.com Search Resources API: pricing, parameters and code examples

`claude-com/search-resources` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find Claude announcements, best-practice articles, guides, webinars or videos about a topic or product, with dates, then read one with get_page (claude.com URLs).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/search-resources"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/search-resources', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-com/search-resources", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-com/search-resources", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-com/search-resources` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 12 rows. Defaults to 1.  |
| `type` | string |  | Resource type.  |
| `query` | string |  | Full-text search, e.g. `subagents` or `prompt caching`.  |
| `product` | string |  | Product slug: claude-code, claude-cowork, claude-design, claude-enterprise, claude-managed-agents, claude-developer-platform, claude-security, claude-tag, claude-apps, claude-for-small-business. Pattern: ^[A-Za-z0-9-]+$.  |
| `category` | string |  | Category slug.  |
| `use_case` | string |  | Use-case slug, e.g. agents, coding, financial-services, legal, sales, security-and-admin. Pattern: ^[A-Za-z0-9-]+$.  |

## Details

Search and list the claude.com resources library (articles and announcements, guides, webinars, videos) newest first, through the same JSON search the site's resources pages call. Filter by full-text `query`, `type`, `category`, `product` and `use_case`; each row has the type, title, URL, date, excerpt, category, products and reading time (webinars add session time, time zone and recording flags). Pages hold 12 rows; pass `page` or follow the continuation. The site serves at most 20 pages (240 rows) per search, so a `result_cap` warning tells you to narrow the filter when `total` exceeds that.

### When to use

To find Claude announcements, best-practice articles, guides, webinars or videos about a topic or product, with dates, then read one with get_page (claude.com URLs).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/search-resources" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Category slug. |
| `page` | number | No | 1-based page of 12 rows. Defaults to 1. |
| `product` | string | No | Product slug: claude-code, claude-cowork, claude-design, claude-enterprise, claude-managed-agents, claude-developer-platform, claude-security, claude-tag, claude-apps, claude-for-small-business. Pattern: ^[A-Za-z0-9-]+$. |
| `query` | string | No | Full-text search, e.g. `subagents` or `prompt caching`. |
| `type` | string | No | Resource type. |
| `use_case` | string | No | Use-case slug, e.g. agents, coding, financial-services, legal, sales, security-and-admin. Pattern: ^[A-Za-z0-9-]+$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "count": 4,
  "has_more": false,
  "observed_at_ms": 1792694709475,
  "page": 1,
  "page_size": 12,
  "product": null,
  "query": "subagents",
  "reachable_total": 4,
  "results": [
    {
      "categories": [
        "best-practices"
      ],
      "category": {
        "name": "Best practices",
        "slug": "best-practices"
      },
      "date": "2026-10-22",
      "duration": null,
      "event_date": null,
      "excerpt": "When building agents in Claude Platform, using fewer subagents in favor of progressively disclosed context and tools can improve quality while reducing cost ...",
      "external_url": null,
      "has_recording": null,
      "products": [
        {
          "name": "Claude Platform",
          "slug": "claude-developer-platform"
        }
      ],
      "read_time_minutes": 18,
      "recurring": null,
      "slug": "building-agents-when-to-fold-subagents-into-your-main-agent-loop",
      "time_zone": null,
      "title": "Building agents: When to fold subagents into your main agent loop",
      "type": "article",
      "url": "https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop",
      "youtube_id": null
    }
  ],
  "source_url": "https://claude.com/api/resources/search?query=subagents&types=article&language=en",
  "total": 4,
  "type": "article",
  "use_case": null
}
```

### Notes

- Data comes from Claude.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/search-resources.json`](../../../catalog/models/claude-com/search-resources.json) · Store page: https://www.sandbase.ai/model/claude-com/search-resources
