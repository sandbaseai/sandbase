# Claude.com Search Resources API: pricing, parameters and code examples

`claude-com/search-resources` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find Claude announcements, best-practice articles, guides, webinars or videos about a topic or product, with dates, then read one with get_page (claude.com URLs).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Searches and lists published resources from claude.com, including announcements, guides, articles, webinars, and videos, ordered newest first. It accepts optional filters for full-text search, resource type, category, product, use case, and page number. Results include metadata such as titles, URLs, publication or event dates, excerpts, and associated products.

### Use cases

- Find recent Claude product announcements and feature release articles.
- Search for official best-practice guides focused on a specific product like Claude Code.
- Retrieve upcoming or past webinar recordings filtered by use case or topic.
- Collect resource URLs to fetch their full text content using [claude-com/get-page](/apis/claude-com/get-page).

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "count": 12,
  "has_more": true,
  "observed_at_ms": 1797167763765,
  "page": 1,
  "page_size": 12,
  "product": null,
  "query": null,
  "reachable_total": 240,
  "results": [
    {
      "categories": [
        "best-practices"
      ],
      "category": {
        "name": "Best practices",
        "slug": "best-practices"
      },
      "date": "2027-01-27T17:00:00.000Z",
      "duration": null,
      "event_date": "2027-01-27T17:00:00.000Z",
      "excerpt": "Cyber incidents are on the rise, and defenders need to move faster than ever.",
      "external_url": null,
      "has_recording": false,
      "products": [],
      "read_time_minutes": null,
      "recurring": false,
      "slug": "best-practices-government-cyber-defense",
      "time_zone": "America/Los_Angeles",
      "title": "Best Practices for Government: Cyber Defense and Incident Response with Claude",
      "type": "webinar",
      "url": "https://claude.com/resources/webinars/best-practices-government-cyber-defense",
      "youtube_id": null
    }
  ],
  "source_url": "https://claude.com/api/resources/search?language=en",
  "total": 559,
  "type": null,
  "use_case": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of resource items returned in the current response page. |
| `page` | The current 1-based page index. |
| `total` | The total number of resources matching the search filters across all pages. |
| `reachable_total` | The maximum number of rows accessible via pagination (capped at 240). |
| `has_more` | Boolean flag indicating whether additional pages of results are available. |
| `results[].title` | The title of the resource item. |
| `results[].type` | The type of the resource, such as article or webinar. |
| `results[].url` | The direct web URL to the published resource on claude.com. |
| `results[].date` | The publication or scheduled timestamp in ISO 8601 UTC format. |
| `results[].products[].slug` | The URL-friendly identifier for a Claude product associated with the resource. |

### Notes

- Results return up to 12 items per page; pass the `page` parameter to navigate sequentially.
- A maximum of 20 pages (240 items) are accessible per query; narrow down searches with `category`, `product`, `type`, or `use_case` if `total` exceeds `reachable_total`.
- Resource URLs returned in `results[].url` can be retrieved directly using [claude-com/get-page](/apis/claude-com/get-page).
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/search-resources.json`](../../../catalog/models/claude-com/search-resources.json) · Store page: https://www.sandbase.ai/model/claude-com/search-resources
