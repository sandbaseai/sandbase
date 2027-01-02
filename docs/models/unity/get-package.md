# Unity UPM Package Details API: pricing, parameters and code examples

`unity/get-package` · data API · Unity · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/unity.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=unity%2Fget-package#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Inspecting a Unity UPM package's latest version, compatible Unity version, dependencies, keywords, and documentation URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=unity%2Fget-package#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=unity%2Fget-package#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "unity/get-package", "package_name": "com.unity.render-pipelines.universal"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('unity/get-package', {'package_name': 'com.unity.render-pipelines.universal'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("unity/get-package", {
  "package_name": "com.unity.render-pipelines.universal"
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
	result, err := c.Run(ctx, "unity/get-package", sandbase.Params{
		"package_name": "com.unity.render-pipelines.universal",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/unity/get-package` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `package_name` | string | yes | UPM package identifier (e.g. 'com.unity.cinemachine', 'com.unity.textmeshpro').  |

## Details

This API retrieves metadata, dependency information, and release history for a Unity Package Manager (UPM) package. It takes a single package identifier string, such as com.unity.cinemachine.

### Use cases

- Checking package compatibility against a target Unity editor version before installation.
- Resolving prerequisite package names and versions for automated project setup.
- Retrieving the direct documentation manual URL for an installed package.
- Auditing whether a project is using the latest available version of a package.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/unity/get-package" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"package_name": "com.unity.cinemachine"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `package_name` | string | Yes | UPM package identifier (e.g. 'com.unity.cinemachine', 'com.unity.textmeshpro'). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dependencies": [
    {
      "name": "com.unity.modules.imgui",
      "version": "1.0.0"
    }
  ],
  "description": "Smart camera tools for passionate creators. \n\nCinemachine 3 is a newer and better version of Cinemachine, but upgrading an existing project from 2.X will lik...",
  "display_name": "Cinemachine",
  "documentation_url": "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/index.html",
  "keywords": [
    "camera"
  ],
  "latest_version": "3.1.8",
  "name": "com.unity.cinemachine",
  "recent_versions": [
    "3.1.8"
  ],
  "source_url": "https://packages.unity.com/com.unity.cinemachine",
  "unity_version": "2022.3",
  "version_count": 90
}
```

### Response fields

| Field | Meaning |
|---|---|
| `name` | The unique reverse-domain identifier of the UPM package. |
| `display_name` | The human-readable package title shown in the Unity Package Manager interface. |
| `latest_version` | The most recently published version string of the package. |
| `unity_version` | The base Unity engine version required to run this package. |
| `dependencies[]` | List of direct package dependencies required by this package. |
| `dependencies[].name` | The package identifier for the dependency. |
| `dependencies[].version` | The minimum required version string for the dependency. |
| `documentation_url` | The full HTTPS URL linking to the official manual for the package. |
| `recent_versions[]` | List of recent package version strings in descending chronological order. |
| `version_count` | The total number of published releases recorded for the package. |

### Notes

- The package_name parameter must use standard reverse-DNS notation (e.g., com.unity.cinemachine).
- Only direct dependencies are returned; transitive dependencies must be resolved by querying each dependency package separately.
- To cross-reference supported editor builds against the reported unity_version, use [unity/list-releases](list-releases.md).
- Data comes from Unity Engine Docs, Releases & Packages and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/unity/get-package.json`](../../../catalog/models/unity/get-package.json) · Store page: https://www.sandbase.ai/model/unity/get-package
