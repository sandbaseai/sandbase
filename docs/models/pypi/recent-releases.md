# PyPI Recent Releases API: pricing, parameters and code examples

`pypi/recent-releases` · data API · PyPI · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Watch for new versions of a package, or discover what was just released or created on PyPI.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves items from PyPI's RSS feeds as structured JSON. It returns either the latest 40 releases for a specified package, or site-wide activity showing either the 100 most recent releases or the 40 newest projects. It accepts optional parameters to target a specific project name or select between site-wide feed types.

### Use cases

- Monitor a specific package to trigger automated tests or builds when a new release is published.
- Track site-wide PyPI releases in near real-time to index or mirror new package versions.
- Discover newly created Python packages as soon as they appear on the index.
- Detect naming patterns or typosquatting campaigns among newly registered project names.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of feed items returned in this response. |
| `feed_title` | The title of the PyPI RSS feed that was queried. |
| `feed_url` | The canonical URL of the PyPI RSS feed source. |
| `observed_at_ms` | The timestamp when the feed data was fetched, represented as Unix time in milliseconds. |
| `items[].project` | The name of the PyPI package. |
| `items[].version` | The version string associated with this specific release. |
| `items[].title` | The headline of the feed entry, typically formatted as the project name and version string. |
| `items[].description` | The short text summary of the package release provided by the maintainer. |
| `items[].link` | The direct web URL to the release page on PyPI. |
| `items[].published_at` | The date and time the release was published, formatted as an RFC 2822 HTTP-date string. |

### Notes

- Project names are normalized according to PEP 503 rules before querying, treating periods, hyphens, underscores, and letter case interchangeably.
- Results reflect a fixed-window feed containing at most 100 items for site-wide updates or 40 items for single-project and new-package feeds, with no pagination or historical lookback.
- For full metadata on a discovered release or project, look up details via [pypi/release](/apis/pypi/release) or [pypi/project](/apis/pypi/project).
- Data comes from PyPI and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pypi/recent-releases.json`](../../../catalog/models/pypi/recent-releases.json) · Store page: https://www.sandbase.ai/model/pypi/recent-releases
