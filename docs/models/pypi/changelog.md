# PyPI Changelog API: pricing, parameters and code examples

`pypi/changelog` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Incrementally track everything that changes on PyPI: poll with the last seen serial.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API returns an incremental stream of PyPI registry events, including project creation, file additions, new releases, and version yanking. It accepts an optional `since_serial` integer to fetch events after that position and an optional `limit` to constrain batch size. Calling the endpoint without `since_serial` returns the current registry head serial with an empty event list to establish a starting point for polling.

### Use cases

- Mirroring PyPI package updates and new releases into internal artifact repositories.
- Triggering automated security scans whenever new packages or files are published.
- Tracking package yank and removal events across the ecosystem to enforce dependency policies.
- Building real-time event feeds and notifications for Python library maintainers.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of changelog events returned in the current response array. |
| `events` | Array of changelog event entries describing package, release, and file changes. |
| `head_serial` | Current highest serial number available on PyPI at the time of the query. |
| `next_serial` | Serial number to pass as since_serial in the next request to continue pagination, or null if caught up to head. |
| `observed_at_ms` | Epoch timestamp in milliseconds indicating when the changelog state was retrieved. |
| `since_serial` | Serial number threshold applied to filter events in this request. |
| `source_url` | Upstream PyPI registry endpoint URL queried for the change stream. |
| `upstream_count` | Total count of events available upstream for the requested range before windowing. |

### Notes

- To begin polling from the present moment, make an initial call without since_serial to capture head_serial, then pass that value as since_serial on the next request.
- When new events are returned, use next_serial to advance the cursor sequentially across subsequent calls.
- To fetch comprehensive metadata for projects or versions identified in the changelog events, use [pypi/project](/apis/pypi/project) or [pypi/release](/apis/pypi/release).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/changelog.json`](../../../catalog/models/pypi/changelog.json) · Store page: https://www.sandbase.ai/model/pypi/changelog
