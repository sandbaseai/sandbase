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

One package's registry document (`registry.npmjs.org/{name}`): identity, description, license, homepage, repository and bug tracker, keywords, author and maintainers, every dist-tag, the latest version and its post time, creation and last-modified times, the version count and how many versions are deprecated. Optionally every version with post time, license and deprecation notice, and the README.

### When to use

Look up an npm package by name or pasted npmjs.com URL: what it is, who maintains it, which versions exist and which tag points where. Use `get_package_version` for one version's dependencies and tarball.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/get-package" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
      "version": "5.2.1"
    }
  ],
  "homepage": "https://expressjs.com/",
  "keywords": [
    "express"
  ],
  "latest_published_at": "2025-12-01T20:49:43.268Z",
  "latest_version": "5.2.1",
  "license": "MIT",
  "maintainers": [
    "wesleytodd"
  ],
  "modified": "2026-09-18T05:35:08.686Z",
  "name": "express",
  "observed_at_ms": 1790282715838,
  "package_url": "https://www.npmjs.com/package/express",
  "repository_url": "git+https://github.com/expressjs/express.git",
  "scope": null,
  "source_url": "https://registry.npmjs.org/express",
  "version_count": 289
}
```

### Notes

- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/get-package.json`](../../../catalog/models/npm/get-package.json) · Store page: https://www.sandbase.ai/model/npm/get-package
