# PyPI Changelog API: pricing, parameters and code examples

`pypi/changelog` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Incrementally track everything that changes on PyPI: poll with the last seen serial.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/changelog"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/changelog', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/changelog", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/changelog", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pypi/changelog` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `since_serial` | number |  | Return events with a serial greater than this (use `next_serial` or `head_serial` from a previous call).  |

## Details

PyPI's global change log over XML-RPC (`changelog_since_serial`): every event (new release, file added, project created, yanked, removed, ...) after a serial, with project, version, timestamp, action and serial, plus the current head serial. Without `since_serial` it returns only the head so a caller can start polling.

### When to use

Incrementally track everything that changes on PyPI: poll with the last seen serial. Upstream serves up to 50 000 events per call; `limit` windows them and `next_serial` resumes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/changelog" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `since_serial` | number | No | Return events with a serial greater than this (use `next_serial` or `head_serial` from a previous call). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 0,
  "events": [],
  "head_serial": 45034299,
  "next_serial": null,
  "observed_at_ms": 1797168186233,
  "since_serial": 45034299,
  "source_url": "https://pypi.org/pypi",
  "upstream_count": 0
}
```

### Notes

- Data comes from PyPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/changelog.json`](../../../catalog/models/pypi/changelog.json) · Store page: https://www.sandbase.ai/model/pypi/changelog
