# PyPI Stats API: pricing, parameters and code examples

`pypi/stats` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Size PyPI as a whole or see which projects dominate its storage.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/stats', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/stats", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/stats", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pypi/stats` with the body above minus `model`.

## Details

This API returns global storage statistics for the Python Package Index (PyPI), including the cumulative file size of all hosted packages and a list of the 100 largest projects. It takes no request parameters.

### Use cases

- Track the overall storage growth and data volume of the PyPI registry over time.
- Identify which individual projects consume the most disk space across all their releases.
- Plan capacity and bandwidth requirements for building local or regional PyPI mirrors.
- Benchmark a specific project's storage footprint against the heaviest packages on the index.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797168187526,
  "source_url": "https://pypi.org/stats/",
  "top_package_count": 100,
  "top_packages": [
    {
      "name": "tf-nightly",
      "normalized_name": "tf-nightly",
      "project_url": "https://pypi.org/project/tf-nightly/",
      "size": 1073693583880
    }
  ],
  "total_packages_size": 54335695562022
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | The Unix timestamp in milliseconds when the storage statistics were recorded. |
| `source_url` | The direct URL to the PyPI statistics endpoint from which the data originated. |
| `top_package_count` | The total number of entries included in the top packages list, fixed at 100. |
| `total_packages_size` | The aggregate file size of all packages hosted on PyPI, measured in bytes. |
| `top_packages[]` | A list of the 100 largest projects on PyPI ranked by aggregate file size. |
| `top_packages[].name` | The display name of the package project. |
| `top_packages[].normalized_name` | The PEP 503 normalized name of the package project. |
| `top_packages[].project_url` | The web URL pointing to the project's page on PyPI. |
| `top_packages[].size` | The cumulative size of all uploaded distribution files for this project, measured in bytes. |

### Notes

- This endpoint requires an empty request body and does not support query parameters or pagination.
- The `top_packages` array is always capped at 100 items sorted in descending order by storage size.
- To inspect individual files and artifact hashes for an individual package, query [pypi/files](/apis/pypi/files) or [pypi/project](/apis/pypi/project).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/stats.json`](../../../catalog/models/pypi/stats.json) · Store page: https://www.sandbase.ai/model/pypi/stats
