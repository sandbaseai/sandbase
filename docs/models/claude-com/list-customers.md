# Claude.com List Customers API: pricing, parameters and code examples

`claude-com/list-customers` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find which companies use Claude for an industry, product or region (case studies), then read a story with get_page.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/list-customers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/list-customers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-com/list-customers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-com/list-customers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-com/list-customers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Case-insensitive text in the customer name, headline or slug.  |
| `limit` | number |  | Rows to return, 1-300. Defaults to 25.  |
| `offset` | number |  | Rows to skip. Defaults to 0.  |
| `region` | string |  | Region slug or name, e.g. `europe`, `north-america`, `asia-pacific`.  |
| `partner` | string |  | Partner slug or name, e.g. `amazon-web-service` or `AWS`.  |
| `product` | string |  | Product slug or name, e.g. `claude-code` or `Claude Platform`.  |
| `industry` | string |  | Industry slug or name, e.g. `financial-services`.  |
| `company_size` | string |  | `startup`, `small`, `medium` or `large`.  |

## Details

Claude customer stories from claude.com/customers, newest first, read from the story list the page embeds (every story, not just the featured ones): customer name, headline, story URL, publication date, industries, company size, Claude products, partner and region. Filter by `q` (name, headline or slug), `industry`, `product`, `company_size`, `region` and `partner` (slug or name, case-insensitive); `facets` lists the accepted values. Window with `limit`/`offset` or the continuation.

### When to use

To find which companies use Claude for an industry, product or region (case studies), then read a story with get_page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/list-customers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_size` | string | No | `startup`, `small`, `medium` or `large`. |
| `industry` | string | No | Industry slug or name, e.g. `financial-services`. |
| `limit` | number | No | Rows to return, 1-300. Defaults to 25. |
| `offset` | number | No | Rows to skip. Defaults to 0. |
| `partner` | string | No | Partner slug or name, e.g. `amazon-web-service` or `AWS`. |
| `product` | string | No | Product slug or name, e.g. `claude-code` or `Claude Platform`. |
| `q` | string | No | Case-insensitive text in the customer name, headline or slug. |
| `region` | string | No | Region slug or name, e.g. `europe`, `north-america`, `asia-pacific`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_size": null,
  "count": 25,
  "facets": {
    "company_size": [
      {
        "name": "Large",
        "slug": "large"
      }
    ],
    "industry": [
      {
        "name": "Automotive",
        "slug": "automotive"
      }
    ],
    "partner": [
      {
        "name": "AWS",
        "slug": "amazon-web-service"
      }
    ],
    "product": [
      {
        "name": "Claude Agent SDK",
        "slug": "claude-agent-sdk"
      }
    ],
    "region": [
      {
        "name": "Africa",
        "slug": "africa"
      }
    ]
  },
  "industry": null,
  "observed_at_ms": 1797167760690,
  "offset": 0,
  "partner": null,
  "product": null,
  "q": null,
  "region": null,
  "results": [
    {
      "company_size": {
        "name": "Medium",
        "slug": "medium"
      },
      "date": "2026-12-10",
      "industries": [
        {
          "name": "Software",
          "slug": "software"
        }
      ],
      "name": "Netomi",
      "partner": null,
      "products": [
        {
          "name": "Claude Platform",
          "slug": "claude-developer-platform"
        }
      ],
      "region": {
        "name": "North America",
        "slug": "north-america"
      },
      "slug": "netomi",
      "title": "A conversation with Puneet Mehta and Justin Wexler about how Netomi is enabling the agentic web with Claude",
      "url": "https://claude.com/customers/netomi"
    }
  ],
  "source_url": "https://claude.com/customers",
  "total": 301,
  "total_stories": 301
}
```

### Notes

- Data comes from Claude.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/list-customers.json`](../../../catalog/models/claude-com/list-customers.json) · Store page: https://www.sandbase.ai/model/claude-com/list-customers
