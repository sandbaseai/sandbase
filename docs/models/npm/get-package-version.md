# npm Get Package Version API: pricing, parameters and code examples

`npm/get-package-version` · data API · npm · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve exactly what `name@version` (or `name@latest`, `name@next`) installs: its dependencies, engines, tarball and integrity hash.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "npm/get-package-version"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('npm/get-package-version', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("npm/get-package-version", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "npm/get-package-version", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/npm/get-package-version` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted https://www.npmjs.com/package/{name}/v/{version} URL; alternative to `name` + `version`.  |
| `name` | string |  | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$.  |
| `version` | string |  | A version (`4.18.2`) or dist-tag (`latest`, `next`). Default `latest`. Pattern: ^[A-Za-z0-9][A-Za-z0-9.+_-]*$.  |

## Details

One published version (or dist-tag) of a package from the registry (`registry.npmjs.org/{name}/{version}`): description, license, deprecation notice, entry points, engines, runtime/dev/peer/optional dependencies with their ranges, install-script flag, tarball URL with shasum, integrity, file count and unpacked size, publisher and git commit.

### When to use

Resolve exactly what `name@version` (or `name@latest`, `name@next`) installs: its dependencies, engines, tarball and integrity hash.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/npm/get-package-version" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | No | Package name as on npm, e.g. `express` or `@types/node` (scoped names unencoded). Pattern: ^(@[A-Za-z0-9~-][A-Za-z0-9._~-]*/)?[A-Za-z0-9~-][A-Za-z0-9._~-]*$. |
| `url` | string | No | A pasted https://www.npmjs.com/package/{name}/v/{version} URL; alternative to `name` + `version`. |
| `version` | string | No | A version (`4.18.2`) or dist-tag (`latest`, `next`). Default `latest`. Pattern: ^[A-Za-z0-9][A-Za-z0-9.+_-]*$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bugs_url": "https://github.com/expressjs/express/issues",
  "dependencies": [
    {
      "name": "accepts",
      "range": "~1.3.8"
    }
  ],
  "deprecated": null,
  "description": "Fast, unopinionated, minimalist web framework",
  "dev_dependencies": [
    {
      "name": "after",
      "range": "0.8.2"
    }
  ],
  "dist": {
    "file_count": 16,
    "integrity": "sha512-5/PsL6iGPdfQ/lKM1UuielYgv3BUoJfz1aUwU9vHZ+J7gyvwdQXFEBIEIaxeGf0GIcreATNyBExtalisDbuMqQ==",
    "shasum": "3fabe08296e930c796c19e3c516979386ba9fd59",
    "tarball": "https://registry.npmjs.org/express/-/express-4.18.2.tgz",
    "unpacked_size": 213863
  },
  "engines": [
    {
      "name": "node",
      "range": ">= 0.10.0"
    }
  ],
  "git_head": "8368dc178af16b91b576c4c1d135f701a0007e5d",
  "has_install_script": false,
  "homepage": "http://expressjs.com/",
  "keywords": [
    "express"
  ],
  "license": "MIT",
  "main": null,
  "name": "express",
  "observed_at_ms": 1790282736251,
  "optional_dependencies": [],
  "package_url": "https://www.npmjs.com/package/express/v/4.18.2",
  "peer_dependencies": [],
  "published_by": "dougwilson",
  "repository_url": "git+https://github.com/expressjs/express.git",
  "source_url": "https://registry.npmjs.org/express/4.18.2",
  "types": null,
  "version": "4.18.2"
}
```

### Notes

- Data comes from npm and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/npm/get-package-version.json`](../../../catalog/models/npm/get-package-version.json) · Store page: https://www.sandbase.ai/model/npm/get-package-version
