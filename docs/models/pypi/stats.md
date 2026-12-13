# PyPI Stats API: pricing, parameters and code examples

`pypi/stats` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Size PyPI as a whole or see which projects dominate its storage.

## Pricing

- **$0.01 per call** (USD)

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

PyPI-wide storage statistics (`/stats/` JSON): total size of all packages and the 100 largest projects by total file size.

### When to use

Size PyPI as a whole or see which projects dominate its storage.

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

### Notes

- Data comes from PyPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/stats.json`](../../../catalog/models/pypi/stats.json) · Store page: https://www.sandbase.ai/model/pypi/stats
