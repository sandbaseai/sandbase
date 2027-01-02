# deps.dev Version API: pricing, parameters and code examples

`deps/version` · data API · deps.dev · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deps-dev.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deps%2Fversion#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Inspect a specific version: is it the default, deprecated, what licence, which advisories apply, is its provenance verified, which repository it came from.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deps%2Fversion#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deps%2Fversion#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deps/version", "name": "next", "system": "NPM", "version": "15.0.0-canary.1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deps/version', {'name': 'next', 'system': 'NPM', 'version': '15.0.0-canary.1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deps/version", {
  "name": "next",
  "system": "NPM",
  "version": "15.0.0-canary.1"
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
	result, err := c.Run(ctx, "deps/version", sandbase.Params{
		"name": "next",
		"system": "NPM",
		"version": "15.0.0-canary.1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deps/version` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Package name exactly as the registry spells it: npm scopes (`@crawlee/puppeteer`), Go module paths (`github.com/gorilla/mux`), Maven `group:artifact` coordinates (`com.google.guava:guava`).  |
| `system` | string | yes | Ecosystem: npm, pypi, go, maven, cargo, nuget or rubygems (either case).  |
| `version` | string | yes | Version string exactly as published (Go keeps its `v` prefix, Maven its qualifier such as `33.7.1-jre`).  |

## Details

This API returns detailed metadata for a specific package version across supported software ecosystems. It requires the ecosystem name, exact package name, and the published version string.

### Use cases

- Verify whether a specific release is flagged as deprecated and check the stated deprecation reason.
- Check the software licenses applied to a specific version for compliance audits.
- Identify published security advisories that target a package release.
- Retrieve links to origin registries, issue trackers, and underlying source repositories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deps/version" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "puppeteer", "system": "NPM", "version": "24.0.0"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Package name exactly as the registry spells it: npm scopes (`@crawlee/puppeteer`), Go module paths (`github.com/gorilla/mux`), Maven `group:artifact` coordinates (`com.google.guava:guava`). |
| `system` | string | Yes | Ecosystem: npm, pypi, go, maven, cargo, nuget or rubygems (either case). |
| `version` | string | Yes | Version string exactly as published (Go keeps its `v` prefix, Maven its qualifier such as `33.7.1-jre`). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "advisory_ids": [],
  "attestations": [],
  "cooldown_end": null,
  "deprecated_reason": "< 24.15.0 is no longer supported",
  "is_default": false,
  "is_deprecated": true,
  "license_details": [],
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
  "observed_at_ms": 1798477994452,
  "published_at": "2025-01-10T07:19:55Z",
  "purl": null,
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
  "slsa_provenances": [],
  "source_url": "https://api.deps.dev/v3/systems/npm/packages/puppeteer/versions/24.0.0",
  "system": "NPM",
  "url": "https://deps.dev/npm/puppeteer/24.0.0",
  "version": "24.0.0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `is_deprecated` | Boolean flag indicating if this package version has been marked as deprecated by maintainers. |
| `deprecated_reason` | The explanation string provided by the registry or maintainers when deprecating the release. |
| `licenses[]` | SPDX license identifiers or declared license names governing this version. |
| `published_at` | The publication timestamp for the release in ISO 8601 UTC format. |
| `links[].label` | Category tag for the external link, such as HOMEPAGE, ISSUE_TRACKER, or ORIGIN. |
| `links[].url` | URL pointing to documentation, registry listings, or issue trackers. |
| `related_projects[].project_id` | Identifier of the connected source project, such as a GitHub repository path. |
| `related_projects[].relation_type` | The nature of the link between the package version and the related project, such as SOURCE_REPO. |

### Notes

- Supported ecosystems for the system parameter are npm, pypi, go, maven, cargo, nuget, and rubygems (case-insensitive).
- Package names and version strings must match upstream registry standards, such as preserving scoped prefixes (`@scope/pkg`), Go's `v` prefix, or Maven qualifiers.
- If the package or specified version does not exist in the database, the API returns a not_found status.
- To inspect security vulnerabilities associated with reported IDs, query [deps/advisory](advisory.md), or use [deps/dependencies](dependencies.md) to inspect its dependency tree.
- Data comes from deps.dev and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deps/version.json`](../../../catalog/models/deps/version.json) · Store page: https://www.sandbase.ai/model/deps/version
