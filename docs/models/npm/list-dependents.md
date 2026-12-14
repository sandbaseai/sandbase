# npm List Dependents API: pricing, parameters and code examples

`npm/list-dependents` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find who uses a package (recent adopters, plugins, wrappers); the total dependents count is in `search_packages` results.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns a paginated list of npm packages that declare a dependency on a given package, ordered with the most recently published packages first. It requires an npm package name, including unscoped or scoped identifiers, and accepts an optional numeric offset cursor for subsequent pages.

### Use cases

- Discover new libraries, wrappers, or plugins built on top of a specific framework.
- Identify recent adopters and downstream consumers of your package after a major release.
- Track downstream usage patterns across the open-source npm ecosystem.
- Audit ecosystem dependencies to evaluate community footprint before making breaking changes.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dependents": [
    {
      "description": "Turn your local AI coding agent logs (Claude Code, Codex, Antigravity, Cursor, Gemini CLI, Windsurf, OpenCode) into a 100% on-device 2026 Wrapped.",
      "dist_tags": [
        {
          "tag": "latest",
          "version": "1.0.4"
        }
      ],
      "maintainers": [
        "abdullahsajid0"
      ],
      "name": "@abdullahsajid0/agent-wrap",
      "package_url": "https://www.npmjs.com/package/@abdullahsajid0/agent-wrap",
      "published_at": "2026-12-13T20:23:10.288Z",
      "publisher": "abdullahsajid0",
      "types_package": null,
      "version": "1.0.4"
    }
  ],
  "observed_at_ms": 1797196965962,
  "offset": 0,
  "package": "express",
  "page_size": 36,
  "source_url": "https://www.npmjs.com/browse/depended/express?offset=0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `dependents[].name` | The full npm package name of the dependent, including any scope prefix. |
| `dependents[].version` | The latest released version string of the dependent package. |
| `dependents[].description` | A brief text summary of the dependent package as defined in its manifest. |
| `dependents[].published_at` | The timestamp indicating when this version was published, formatted as an ISO 8601 UTC string. |
| `dependents[].publisher` | The npm username of the account that published the release. |
| `dependents[].maintainers[]` | A list of npm usernames authorized as maintainers of the dependent package. |
| `dependents[].package_url` | The direct web URL to the package page on npmjs.com. |
| `offset` | The current item offset index returned for this page. |
| `page_size` | The maximum number of dependent package records returned per page, fixed at 36. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the dependent data was retrieved. |

### Notes

- The `package` parameter supports scoped names like `@types/node` directly without URL-encoding.
- Pagination is handled via the numeric `cursor` parameter representing item offsets in increments of 36.
- Packages that do not exist return a `not_found` error, distinguishing them from valid packages that have zero dependents.
- To find the aggregate dependent count rather than the itemized list, use [npm/search-packages](/apis/npm/search-packages).
- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/list-dependents.json`](../../../catalog/models/npm/list-dependents.json) · Store page: https://www.sandbase.ai/model/npm/list-dependents
