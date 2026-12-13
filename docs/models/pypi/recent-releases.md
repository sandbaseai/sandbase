# PyPI Recent Releases API: pricing, parameters and code examples

`pypi/recent-releases` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Watch for new versions of a package, or discover what was just released or created on PyPI.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pypi/recent-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pypi/recent-releases', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pypi/recent-releases", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pypi/recent-releases", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pypi/recent-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `feed` | string |  | Site-wide feed when `project` is omitted: `updates` (latest releases, default) or `packages` (newest projects).  |
| `project` | string |  | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$.  |

## Details

PyPI's RSS feeds: the latest 40 releases of one project (`/rss/project/{project}/releases.xml`), or site-wide the latest 100 releases (`feed: updates`) or 40 newest projects (`feed: packages`). Each item carries project, version, link, summary, author and publication time.

### When to use

Watch for new versions of a package, or discover what was just released or created on PyPI. Fixed windows; no history beyond the feed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pypi/recent-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `feed` | string | No | Site-wide feed when `project` is omitted: `updates` (latest releases, default) or `packages` (newest projects). |
| `project` | string | No | Project name as on PyPI, any spelling: PEP 503 normalization (case-insensitive, `-`/`_`/`.` equivalent) is applied before the request. Pattern: ^[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 100,
  "feed_title": "PyPI recent updates",
  "feed_url": "https://pypi.org/rss/updates.xml",
  "items": [
    {
      "author": null,
      "description": "Regression by shaping importance-ordered vectors in 3D space",
      "link": "https://pypi.org/project/kup3d/0.1.0/",
      "project": "kup3d",
      "published_at": "Sun, 13 Dec 2026 12:17:52 GMT",
      "title": "kup3d 0.1.0",
      "version": "0.1.0"
    }
  ],
  "observed_at_ms": 1797168187236
}
```

### Notes

- Data comes from PyPI through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/recent-releases.json`](../../../catalog/models/pypi/recent-releases.json) · Store page: https://www.sandbase.ai/model/pypi/recent-releases
