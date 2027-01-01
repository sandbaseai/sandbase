# deps.dev Version Batch API: pricing, parameters and code examples

`deps/version-batch` · data API · deps.dev · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deps-dev.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deps%2Fversion-batch#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Look up many exact versions at once (a lockfile, a list of packages) instead of calling `version` repeatedly; pair with `dependents` for counts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deps%2Fversion-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deps%2Fversion-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deps/version-batch", "versions": [{"name": "next", "system": "npm", "version": "15.0.0-canary.1"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deps/version-batch', {'versions': [{'name': 'next', 'system': 'npm', 'version': '15.0.0-canary.1'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deps/version-batch", {
  "versions": [
    {
      "name": "next",
      "system": "npm",
      "version": "15.0.0-canary.1"
    }
  ]
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "deps/version-batch", sandbase.Params{
		"versions": []any{map[string]any{
			"name": "next",
			"system": "npm",
			"version": "15.0.0-canary.1",
		}},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deps/version-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | `next_cursor` from a previous page of the same batch.  |
| `versions` | array | yes | Between 1 and 100 version keys.  |

## Details

Up to 100 version records in one upstream call (v3alpha `POST /versionbatch`): for each requested `{system, name, version}` the full version record (as `version`, plus purl and cooldown) or `found: false` when deps.dev does not know it. Large batches page through `cursor`.

### When to use

Look up many exact versions at once (a lockfile, a list of packages) instead of calling `version` repeatedly; pair with `dependents` for counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deps/version-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"versions": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | `next_cursor` from a previous page of the same batch. |
| `versions` | array<string> | Yes | Between 1 and 100 version keys. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "found_count": 2,
  "next_cursor": null,
  "observed_at_ms": 1790236487580,
  "requested_count": 2,
  "response_count": 2,
  "responses": [
    {
      "found": true,
      "name": "puppeteer",
      "record": {
        "advisory_ids": [],
        "attestations": [
          {
            "commit": "15684eb7f1adf98c1c0c4a5d23a154b7995e947e",
            "source_repository": "https://github.com/puppeteer/puppeteer",
            "type": "https://slsa.dev/provenance/v1",
            "url": "https://registry.npmjs.org/-/npm/v1/attestations/puppeteer@25.12.0",
            "verified": true
          }
        ],
        "cooldown_end": "2026-10-08T12:57:22Z",
        "deprecated_reason": null,
        "is_default": true,
        "is_deprecated": false,
        "license_details": [
          {
            "license": "Apache-2.0",
            "spdx": "Apache-2.0"
          }
        ],
        "licenses": [
          "Apache-2.0"
        ],
        "links": [
          {
            "label": "HOMEPAGE",
            "url": "https://github.com/puppeteer/puppeteer/tree/main#readme"
          }
        ],
        "name": "puppeteer",
        "published_at": "2026-09-23T12:57:22Z",
        "purl": "pkg:npm/puppeteer@25.12.0",
        "registries": [
          "https://registry.npmjs.org/"
        ],
        "related_projects": [
          {
            "project_id": "github.com/puppeteer/puppeteer",
            "relation_provenance": "UNVERIFIED_METADATA",
            "relation_type": "ISSUE_TRACKER"
          }
        ],
        "slsa_provenances": [
          {
            "commit": "15684eb7f1adf98c1c0c4a5d23a154b7995e947e",
            "source_repository": "https://github.com/puppeteer/puppeteer",
            "url": "https://registry.npmjs.org/-/npm/v1/attestations/puppeteer@25.12.0",
            "verified": true
          }
        ],
        "system": "NPM",
        "url": "https://deps.dev/npm/puppeteer/25.12.0",
        "version": "25.12.0"
      },
      "system": "NPM",
      "version": "25.12.0"
    }
  ],
  "source_url": "https://api.deps.dev/v3alpha/versionbatch"
}
```

### Notes

- Data comes from deps.dev and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deps/version-batch.json`](../../../catalog/models/deps/version-batch.json) · Store page: https://www.sandbase.ai/model/deps/version-batch
