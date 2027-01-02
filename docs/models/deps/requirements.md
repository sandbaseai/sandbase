# deps.dev Requirements API: pricing, parameters and code examples

`deps/requirements` · data API · deps.dev · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deps-dev.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deps%2Frequirements#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Read what a version declares it needs (version ranges, dev/peer/optional groups, extras and environment markers) rather than what was resolved; works for versions whose graph is not resolved yet.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deps%2Frequirements#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deps%2Frequirements#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deps/requirements", "name": "next", "system": "NPM", "version": "15.0.0-canary.1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deps/requirements', {'name': 'next', 'system': 'NPM', 'version': '15.0.0-canary.1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deps/requirements", {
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
	result, err := c.Run(ctx, "deps/requirements", sandbase.Params{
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

Same call via the path form: `POST /v1/api/deps/requirements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Package name exactly as the registry spells it: npm scopes (`@crawlee/puppeteer`), Go module paths (`github.com/gorilla/mux`), Maven `group:artifact` coordinates (`com.google.guava:guava`).  |
| `system` | string | yes | Ecosystem: npm, pypi, go, maven, cargo, nuget or rubygems (either case).  |
| `version` | string | yes | Version string exactly as published (Go keeps its `v` prefix, Maven its qualifier such as `33.7.1-jre`).  |

## Details

This API returns the declared, unresolved dependency requirements and manifest data for a specific package version. It accepts a package name, ecosystem system identifier, and exact version string. The response includes a normalized dependencies list alongside the ecosystem's raw manifest object.

### Use cases

- Inspect declared version ranges and environment markers before resolving a full dependency tree.
- Extract package-defined feature flags and language runtime constraints like required Python versions.
- Categorize dependencies by group type, such as regular, development, or optional dependencies.
- Read dependency constraints for newly published package versions that have not yet had their dependency graph resolved.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deps/requirements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "requests", "system": "PYPI", "version": "2.32.5"}'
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
  "dependencies": [
    {
      "environment_marker": null,
      "extras": null,
      "kind": "regular",
      "name": "charset-normalizer",
      "requirement": "<4,>=2"
    }
  ],
  "ecosystem": "pypi",
  "name": "requests",
  "observed_at_ms": 1798477989696,
  "requirements": {
    "dependencies": [
      {
        "environmentMarker": "",
        "extras": "",
        "projectName": "charset-normalizer",
        "versionSpecifier": "<4,>=2"
      }
    ],
    "externalDependencies": [],
    "providedExtras": [
      {
        "name": "security"
      }
    ],
    "requiredPythonVersion": ">=3.9"
  },
  "source_url": "https://api.deps.dev/v3/systems/pypi/packages/requests/versions/2.32.5:requirements",
  "system": "PYPI",
  "url": "https://deps.dev/pypi/requests/2.32.5/requirements",
  "version": "2.32.5"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `dependencies[].name` | The name of the declared dependency package. |
| `dependencies[].requirement` | The declared version constraint or range expression required by the package. |
| `dependencies[].kind` | The dependency type or group classification, such as regular or dev. |
| `dependencies[].environment_marker` | The environment or platform constraint expression attached to the dependency, or null if not applicable. |
| `dependencies[].extras` | The feature tags or optional variant flags requested for the dependency, or null if not specified. |
| `requirements` | The raw, ecosystem-specific manifest object preserving registry-native fields, extras, and constraints. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the requirements data was recorded. |
| `version` | The package version string matching the request. |

### Notes

- Input package names and versions must match registry conventions exactly, including npm scopes, Go module URLs, or Maven group and artifact pairings.
- Normalized entries in dependencies[] are provided for npm and PyPI; other ecosystems provide their manifest details exclusively inside the requirements object.
- To view fully resolved dependency graphs instead of declared version constraints, query [deps/dependencies](dependencies.md).
- Data comes from deps.dev and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deps/requirements.json`](../../../catalog/models/deps/requirements.json) · Store page: https://www.sandbase.ai/model/deps/requirements
