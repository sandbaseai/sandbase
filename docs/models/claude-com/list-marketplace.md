# Claude.com List Marketplace API: pricing, parameters and code examples

`claude-com/list-marketplace` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find which connectors or plugins exist for a tool or task (for example a CRM, Google Drive or code review), who posts them, which Claude surfaces they work with and their MCP server URLs, or to look up one entry…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-com/list-marketplace"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('claude-com/list-marketplace', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("claude-com/list-marketplace", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "claude-com/list-marketplace", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/claude-com/list-marketplace` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `kind` | string |  | Which directory to read. Defaults to `connectors`.  |
| `slug` | string |  | One entry by slug, e.g. `google-drive` or `frontend-design`.  |
| `sort` | string |  | Defaults to `popular`.  |
| `limit` | number |  | Rows to return, 1-200. Defaults to 25.  |
| `query` | string |  | Case-insensitive text in the name, slug, description or publisher.  |
| `offset` | number |  | Rows to skip. Defaults to 0.  |
| `category` | string |  | Connector category slug, e.g. `productivity`, `data-analytics`, `developer-tools` (see `facets.category`). Connectors only.  |
| `works_with` | string |  | Claude surface: `claude`, `claude-code`, `claude-desktop` or `claude-api`.  |
| `connector_type` | string |  | Connectors only: hosted MCP servers or desktop extensions.  |

## Details

Entries of the Claude connectors and plugins marketplace (claude.com/marketplace), read from the directory list the marketplace pages embed: every connector (about 1,000 remote MCP servers and desktop extensions) or every plugin (about 340). Each entry has its stable id, name, slug, claude.com URL, one-line description, publisher, categories, the Claude surfaces it works with, connector type, MCP server URL, verification, install or popularity numbers and the date added. Filter by `query` (name, slug, description or publisher), `category`, `works_with` and `connector_type`; `slug` returns one entry (`not_found` when absent). Sort like the site: `popular` (default), `trending`, `new` or `alphabetical`. `facets` counts every category and surface. Window with `limit`/`offset` or the continuation.

### When to use

To find which connectors or plugins exist for a tool or task (for example a CRM, Google Drive or code review), who posts them, which Claude surfaces they work with and their MCP server URLs, or to look up one entry by slug. Read an entry's full page with get_page on its URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/claude-com/list-marketplace" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Connector category slug, e.g. `productivity`, `data-analytics`, `developer-tools` (see `facets.category`). Connectors only. |
| `connector_type` | string | No | Connectors only: hosted MCP servers or desktop extensions. |
| `kind` | string | No | Which directory to read. Defaults to `connectors`. |
| `limit` | number | No | Rows to return, 1-200. Defaults to 25. |
| `offset` | number | No | Rows to skip. Defaults to 0. |
| `query` | string | No | Case-insensitive text in the name, slug, description or publisher. |
| `slug` | string | No | One entry by slug, e.g. `google-drive` or `frontend-design`. |
| `sort` | string | No | Defaults to `popular`. |
| `works_with` | string | No | Claude surface: `claude`, `claude-code`, `claude-desktop` or `claude-api`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "connector_type": null,
  "count": 1,
  "facets": {
    "category": [
      {
        "count": 427,
        "value": "productivity"
      }
    ],
    "works_with": [
      {
        "count": 869,
        "value": "claude"
      }
    ]
  },
  "kind": "connectors",
  "observed_at_ms": 1792694709673,
  "offset": 0,
  "query": null,
  "results": [
    {
      "added_at": "2025-11-12T00:00:00.000Z",
      "categories": [
        "productivity"
      ],
      "connector_type": "remote",
      "description": "Connect your Notion workspace to search, update, and power workflows across tools",
      "id": "wf.68b0619053b61cf2e850aa90",
      "installs": null,
      "is_new": false,
      "kind": "connector",
      "name": "Notion",
      "popularity_score": 22369,
      "publisher": "Notion",
      "publisher_url": "https://notion.com/",
      "server_url": "https://mcp.notion.com/mcp",
      "slug": "notion",
      "trending": false,
      "trending_score": 49362,
      "url": "https://claude.com/marketplace/connectors/notion",
      "verified": "partner",
      "works_with": [
        "claude"
      ]
    }
  ],
  "slug": "notion",
  "sort": "popular",
  "source_url": "https://claude.com/marketplace/connectors-plugins",
  "total": 1,
  "total_entries": 1004,
  "works_with": null
}
```

### Notes

- Data comes from Claude.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/list-marketplace.json`](../../../catalog/models/claude-com/list-marketplace.json) · Store page: https://www.sandbase.ai/model/claude-com/list-marketplace
