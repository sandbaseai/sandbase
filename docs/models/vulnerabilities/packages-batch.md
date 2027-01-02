# Vulnerabilities Batch Package Check API: pricing, parameters and code examples

`vulnerabilities/packages-batch` · data API · Vulnerabilities · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vulnerabilities.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vulnerabilities%2Fpackages-batch#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up known advisory counts and security advisory identifiers for up to 20 software packages by ecosystem, name, and version.

## Pricing

- Depends on parameters (`params.targets`).

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.max(1.0, len(params.targets ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fpackages-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vulnerabilities%2Fpackages-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vulnerabilities/packages-batch", "targets": ["PyPI:django"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vulnerabilities/packages-batch', {'targets': ['PyPI:django']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vulnerabilities/packages-batch", {
  "targets": [
    "PyPI:django"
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
	result, err := c.Run(ctx, "vulnerabilities/packages-batch", sandbase.Params{
		"targets": []any{"PyPI:django"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vulnerabilities/packages-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |
| `targets` | array | yes | Up to 20 different packages, as an array of ecosystem:name@version, such as npm:lodash@4.17.15 or PyPI:django@3.2. The version is optional, except for npm names that start with @. Each package is charged. For an…  |

## Details

This endpoint returns known vulnerability counts and advisory identifiers for a batch of software packages. Supply an array of up to 20 targets formatted with ecosystem, package name, and optional version strings. The response preserves target ordering and flags packages that have no matching advisories.

### Use cases

- Scan a software bill of materials for security advisories across multiple dependencies.
- Audit dependency lists in continuous integration pipelines before deployment.
- Assess open-source libraries for unpatched security issues across different language ecosystems.
- Verify whether specific versions of application dependencies contain reported vulnerabilities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vulnerabilities/packages-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"targets": ["npm:lodash@4.17.15", "PyPI:django@3.2"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `targets` | array<string> | Yes | Up to 20 different packages, as an array of ecosystem:name@version, such as npm:lodash@4.17.15 or PyPI:django@3.2. The version is optional, except for npm names that start with @. Each package is charged. For an ecosystem with a release, such as Debian:12, use package_vulnerabilities. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "packages_batch",
  "count": 2,
  "platform": "vulnerabilities",
  "results": [
    {
      "advisory_ids": [
        "GHSA-29mw-wpgm-hmr9"
      ],
      "attribution": "Open-source vulnerability data from OSV.dev (https://osv.dev); Chainguard and Wolfi commercial-restricted advisories are excluded.",
      "collected_at": "2026-12-27T14:59:16+00:00",
      "ecosystem": "npm",
      "license": "OSV-Multi-Open-Source",
      "package_name": "lodash",
      "platform": "vulnerabilities",
      "rank": 1,
      "source": "osv",
      "version": "4.17.15",
      "vulnerability_count": 5
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of package result entries in the response. |
| `results[].package_name` | The name of the evaluated software package. |
| `results[].ecosystem` | The package manager or repository ecosystem of the package. |
| `results[].version` | The package version evaluated in the advisory check. |
| `results[].vulnerability_count` | The total number of known advisories affecting the package. |
| `results[].advisory_ids[]` | A security advisory identifier associated with the package. |
| `results[].rank` | The numerical order of the package matching the input target sequence. |

### Notes

- Accepts up to 20 target strings formatted as ecosystem:name@version, where version is optional except for scoped npm packages beginning with @.
- Packages with no known advisories return a vulnerability_count of 0.
- The limit parameter accepts an integer of 1 or more to cap the total rows returned.

### Pricing

$0.001 per item in `targets`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vulnerabilities/packages-batch.json`](../../../catalog/models/vulnerabilities/packages-batch.json) · Store page: https://www.sandbase.ai/model/vulnerabilities/packages-batch
