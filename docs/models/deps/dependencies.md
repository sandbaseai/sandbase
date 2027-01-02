# deps.dev Dependencies API: pricing, parameters and code examples

`deps/dependencies` · data API · deps.dev · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deps-dev.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deps%2Fdependencies#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

See what a version pulls in transitively and how (which requirement led to which resolved version).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deps%2Fdependencies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deps%2Fdependencies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deps/dependencies", "name": "next", "system": "NPM", "version": "15.0.0-canary.1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deps/dependencies', {'name': 'next', 'system': 'NPM', 'version': '15.0.0-canary.1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deps/dependencies", {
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
	result, err := c.Run(ctx, "deps/dependencies", sandbase.Params{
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

Same call via the path form: `POST /v1/api/deps/dependencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Package name exactly as the registry spells it: npm scopes (`@crawlee/puppeteer`), Go module paths (`github.com/gorilla/mux`), Maven `group:artifact` coordinates (`com.google.guava:guava`).  |
| `system` | string | yes | Ecosystem: npm, pypi, go, maven, cargo, nuget or rubygems (either case).  |
| `version` | string | yes | Version string exactly as published (Go keeps its `v` prefix, Maven its qualifier such as `33.7.1-jre`).  |

## Details

This API returns the fully resolved dependency graph for a specific package version across supported package ecosystems. It provides a list of all nodes representing direct and transitive dependencies alongside the directed edges connecting them. To query the graph, provide the package ecosystem, exact package name, and version string.

### Use cases

- Inspect the entire tree of direct and transitive dependencies introduced by a specific release.
- Trace which parent dependency and version constraint introduced a specific indirect package.
- Check whether a package version includes bundled dependencies or encountered dependency resolution errors.
- Audit software supply chains for deep transitive dependencies across ecosystems like npm, PyPI, Maven, and Cargo.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deps/dependencies" \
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
  "dependency_count": 4,
  "direct_count": 4,
  "edges": [
    {
      "from": 0,
      "requirement": ">=2017.4.17",
      "to": 1
    }
  ],
  "error": null,
  "indirect_count": 0,
  "name": "requests",
  "nodes": [
    {
      "bundled": false,
      "errors": [],
      "index": 0,
      "name": "requests",
      "relation": "SELF",
      "system": "PYPI",
      "url": "https://deps.dev/pypi/requests/2.32.5",
      "version": "2.32.5"
    }
  ],
  "nodes_with_errors": 0,
  "observed_at_ms": 1798477983858,
  "source_url": "https://api.deps.dev/v3/systems/pypi/packages/requests/versions/2.32.5:dependencies",
  "system": "PYPI",
  "url": "https://deps.dev/pypi/requests/2.32.5/dependencies",
  "version": "2.32.5"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `dependency_count` | Total count of direct and indirect dependencies resolved in the graph. |
| `direct_count` | Number of direct dependencies required immediately by the root package. |
| `indirect_count` | Number of transitive dependencies pulled in indirectly through other packages. |
| `nodes[]` | List of package versions present in the dependency graph, where node at index 0 represents the requested package itself. |
| `nodes[].relation` | Relationship of the dependency node relative to the root package, such as 'SELF', 'DIRECT', or 'INDIRECT'. |
| `nodes[].bundled` | Boolean flag indicating whether the dependency is bundled directly inside the parent package. |
| `edges[]` | Directed connections in the graph linking a parent package node to a resolved dependency node. |
| `edges[].from` | Index of the source node in the nodes array that declares the dependency requirement. |
| `edges[].to` | Index of the target node in the nodes array representing the resolved dependency package version. |
| `edges[].requirement` | Version requirement or constraint string specified by the source node that led to the resolved version. |

### Notes

- Package names must match registry conventions exactly, including npm scopes (`@crawlee/puppeteer`), Go module paths (`github.com/gorilla/mux`), and Maven coordinates (`group:artifact`).
- The `system` field accepts case-insensitive ecosystem names: `npm`, `pypi`, `go`, `maven`, `cargo`, `nuget`, or `rubygems`.
- Node index 0 is always the root package specified in the request.
- If a version is unknown or has not been resolved into a full graph yet, use [deps/requirements](requirements.md) to inspect unresolved dependency requirements.
- Data comes from deps.dev and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deps/dependencies.json`](../../../catalog/models/deps/dependencies.json) · Store page: https://www.sandbase.ai/model/deps/dependencies
