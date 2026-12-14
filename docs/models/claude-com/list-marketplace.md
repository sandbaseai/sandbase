# Claude.com List Marketplace API: pricing, parameters and code examples

`claude-com/list-marketplace` · data API · Claude · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find which connectors or plugins exist for a tool or task (for example a CRM, Google Drive or code review), who posts them, which Claude surfaces they work with and their MCP server URLs, or to look up one entry…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns connector and plugin directory entries from the Claude marketplace, including metadata, publisher details, surface compatibility, and MCP server endpoints. Accepts filters for categories, connector types, Claude surfaces, and text search, or looks up a single record by slug. All request parameters are optional and default to listing connectors sorted by popularity.

### Use cases

- Look up the remote MCP server URL and publisher for a specific integration like Google Drive.
- List all connectors compatible with Claude Code or Claude Desktop under the developer-tools category.
- Track newly added or trending Claude marketplace plugins and connectors.
- Retrieve category and surface counts to display navigation filters across the directory.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "connector_type": null,
  "count": 25,
  "facets": {
    "category": [
      {
        "count": 600,
        "value": "productivity"
      }
    ],
    "works_with": [
      {
        "count": 1165,
        "value": "claude"
      }
    ]
  },
  "kind": "connectors",
  "observed_at_ms": 1797167760442,
  "offset": 0,
  "query": null,
  "results": [
    {
      "added_at": "2026-03-18T00:00:00.000Z",
      "categories": [
        "data-analytics"
      ],
      "connector_type": "remote",
      "description": "Search, read, and upload files instantly",
      "id": "wf.699d18f8c21222a208e0364c",
      "installs": null,
      "is_new": false,
      "kind": "connector",
      "name": "Google Drive",
      "popularity_score": 25171,
      "publisher": "Google",
      "publisher_url": "https://cloud.google.com/",
      "server_url": "https://drivemcp.googleapis.com/mcp/v1",
      "slug": "google-drive",
      "trending": false,
      "trending_score": 63337,
      "url": "https://claude.com/marketplace/connectors/google-drive",
      "verified": "partner",
      "works_with": [
        "claude"
      ]
    }
  ],
  "slug": null,
  "sort": "popular",
  "source_url": "https://claude.com/marketplace/connectors-plugins",
  "total": 1302,
  "total_entries": 1302,
  "works_with": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of items returned in the current response page. |
| `total` | The total number of entries matching the specified filter criteria. |
| `facets.category[]` | Objects containing category slugs and their total occurrence counts across matching items. |
| `results[].id` | The stable unique identifier assigned to the connector or plugin. |
| `results[].server_url` | The remote MCP server base URL used by Claude to communicate with the connector. |
| `results[].works_with[]` | The Claude interfaces that support the tool, such as claude, claude-api, or claude-code. |
| `results[].connector_type` | The deployment type of the connector, indicating remote hosted MCP servers or desktop extensions. |
| `results[].popularity_score` | An integer metric indicating the overall usage and popularity rank on the marketplace. |
| `results[].added_at` | The ISO 8601 UTC timestamp recording when the entry was published to the marketplace. |

### Notes

- Paginate results using `limit` (between 1 and 200, defaulting to 25) and `offset` (defaulting to 0).
- Provide `slug` to fetch a single entry; unmatched slugs return a `not_found` status.
- Category and connector type filters only apply when `kind` is set to `connectors`.
- To retrieve full page content for an entry's URL, query [claude-com/get-page](/apis/claude-com/get-page).
- Data comes from Claude.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/claude-com/list-marketplace.json`](../../../catalog/models/claude-com/list-marketplace.json) · Store page: https://www.sandbase.ai/model/claude-com/list-marketplace
