# npm List Dependents API: pricing, parameters and code examples

`npm/list-dependents` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages` results.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/list-dependents", "package": "express"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/list-dependents', {'package': 'express'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/list-dependents", {
  "package": "express"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/list-dependents", sandbase.Params{
	"package": "express",
})
```

Same call via the path form: `POST /v1/api/npm/list-dependents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | `next_cursor` from a previous page (offset in items). Pattern: ^[0-9]+$.  |
| `package` | string | yes | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$.  |

## Details

Packages that depend on a package, most recently published first, from npmjs.com's dependents listing (`/browse/depended/{name}?offset=`): 36 per page with latest version, description, publisher, maintainers, dist-tags and post time. `cursor` is the offset of the next page. An unknown package is `not_found` (checked against the registry, because the listing answers an empty page for both unknown packages and packages without dependents). Served from a public cache of up to 4 hours.

### When to use

Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages` results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/list-dependents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"package": "express"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | `next_cursor` from a previous page (offset in items). Pattern: ^[0-9]+$. |
| `package` | string | Yes | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dependents": [
    {
      "description": "Constructor MCP server — build and deploy web apps from natural language via Claude Code",
      "dist_tags": [
        {
          "tag": "latest",
          "version": "1.0.2"
        }
      ],
      "maintainers": [
        "esteban_dev"
      ],
      "name": "@useconstructor/mcp",
      "package_url": "https://www.npmjs.com/package/@useconstructor/mcp",
      "published_at": "2026-09-24T20:03:44.900Z",
      "publisher": "esteban_dev",
      "types_package": null,
      "version": "1.0.2"
    }
  ],
  "observed_at_ms": 1790282772367,
  "offset": 0,
  "package": "express",
  "page_size": 36,
  "source_url": "https://www.npmjs.com/browse/depended/express?offset=0"
}
```

### Notes

- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/list-dependents.json`](../../../catalog/models/npm/list-dependents.json) · Store page: https://www.sandbase.ai/model/npm/list-dependents
