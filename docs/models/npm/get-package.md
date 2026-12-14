# npm Get Package API: pricing, parameters and code examples

`npm/get-package` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up an npm package by name or pasted npmjs.com URL: what it is, who maintains it, which versions exist and which tag points where.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/get-package"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/get-package', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/get-package", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/get-package", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/npm/get-package` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted https://www.npmjs.com/package/{name} URL; alternative to `name`.  |
| `name` | string |  | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$.  |
| `include_readme` | boolean |  | Also return the README markdown (often tens of KB).  |
| `include_versions` | boolean |  | Also return `versions[]` (one entry per published version; thousands for long-lived packages).  |

## Details

This API retrieves metadata for an npm package, including its description, license, maintainers, release timestamps, and distribution tags. You can query packages using either their package name (such as `express` or scoped `@types/node`) or a direct npm package URL. Optional parameters allow including the complete version history or full README text.

### Use cases

- Inspect current distribution tags and latest published releases for a package.
- Check package metadata such as maintainers, licenses, and repository URLs for security auditing.
- Determine the total release count and proportion of deprecated versions before adding a dependency.
- Track package update timestamps to check if a project is actively maintained.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/get-package" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "express"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_readme` | boolean | No | Also return the README markdown (often tens of KB). |
| `include_versions` | boolean | No | Also return `versions[]` (one entry per published version; thousands for long-lived packages). |
| `name` | string | No | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$. |
| `url` | string | No | A pasted https://www.npmjs.com/package/{name} URL; alternative to `name`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author": "TJ Holowaychuk",
  "bugs_url": "https://github.com/expressjs/express/issues",
  "created": "2010-12-29T19:38:25.450Z",
  "deprecated_version_count": 173,
  "description": "Fast, unopinionated, minimalist web framework",
  "dist_tags": [
    {
      "tag": "latest",
      "version": "5.3.0"
    }
  ],
  "homepage": "https://expressjs.com/",
  "keywords": [
    "express"
  ],
  "latest_published_at": "2026-10-09T12:56:54.505Z",
  "latest_version": "5.3.0",
  "license": "MIT",
  "maintainers": [
    "wesleytodd"
  ],
  "modified": "2026-11-07T17:35:30.254Z",
  "name": "express",
  "observed_at_ms": 1797263143739,
  "package_url": "https://www.npmjs.com/package/express",
  "repository_url": "git+https://github.com/expressjs/express.git",
  "scope": null,
  "source_url": "https://registry.npmjs.org/express",
  "version_count": 290
}
```

### Response fields

| Field | Meaning |
|---|---|
| `name` | The npm package name, including scope if applicable. |
| `description` | A brief text summary of the package from its package manifest. |
| `dist_tags[].tag` | The distribution tag label, such as 'latest' or 'beta'. |
| `dist_tags[].version` | The semver release version mapped to this distribution tag. |
| `version_count` | The total number of versions published to the registry for this package. |
| `deprecated_version_count` | The number of published versions that have been flagged as deprecated. |
| `latest_published_at` | The ISO 8601 timestamp indicating when the latest version was published. |
| `maintainers[]` | The npm usernames of current maintainers who have publishing access. |
| `license` | The SPDX license identifier declared for the package. |

### Notes

- You must supply either `name` or `url`; scoped packages should be unencoded in the `name` field (e.g., `@types/node`).
- Setting `include_versions` or `include_readme` to `true` increases response payload sizes significantly for large packages.
- To retrieve dependency trees, metadata, or tarball URLs for a single specific release, use [npm/get-package-version](/apis/npm/get-package-version).
- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/get-package.json`](../../../catalog/models/npm/get-package.json) · Store page: https://www.sandbase.ai/model/npm/get-package
