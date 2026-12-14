# Wayback Machine History API: pricing, parameters and code examples

`wayback-machine/history` · data API · Internet Archive · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wayback-machine/history", "url": "https://www.firecrawl.dev/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wayback-machine/history', {'url': 'https://www.firecrawl.dev/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("wayback-machine/history", {
  "url": "https://www.firecrawl.dev/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "wayback-machine/history", sandbase.Params{
	"url": "https://www.firecrawl.dev/",
})
```

Same call via the path form: `POST /v1/api/wayback-machine/history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Url.  |
| `date` | string |  | Pattern: ^[0-9]{8}$.  |
| `limit` | number |  | Limit.  |

## Details

This API retrieves historical Wayback Machine archive snapshots for a specific URL, returning replay links, HTTP status codes, and the years archive data is available. It requires a webpage URL and optionally accepts a specific date in YYYYMMDD format or a limit on the number of snapshots returned.

### Use cases

- Retrieve the earliest indexed snapshots of a website to determine when a page first appeared online.
- Find the archived snapshot of a webpage closest to midnight UTC on a specific target date.
- Inspect historical HTTP status codes to see when a URL previously returned errors or redirects.
- Check which calendar years contain archived snapshots for a given URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wayback-machine/history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.firecrawl.dev/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Pattern: ^[0-9]{8}$. |
| `limit` | number | No | Limit. |
| `url` | string | Yes | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_years": [
    2024
  ],
  "captures": [
    {
      "archive_url": "https://web.archive.org/web/20240413234824/https://www.firecrawl.dev/",
      "status": 200,
      "timestamp": "20240413234824"
    }
  ],
  "exact_date_match": null,
  "mode": "oldest",
  "requested_date": null,
  "url": "https://www.firecrawl.dev/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `available_years[]` | List of calendar years with indexed snapshots recorded for the URL. |
| `captures[]` | Array of snapshot records matching the request criteria. |
| `captures[].archive_url` | Direct URL on web.archive.org used to replay the captured snapshot. |
| `captures[].status` | HTTP status code received by the crawler at the time of the capture. |
| `captures[].timestamp` | Capture time formatted as a 14-digit string in YYYYMMDDhhmmss UTC format. |
| `exact_date_match` | Match metadata for queries targeting a specific date, or null when retrieving oldest records. |
| `mode` | Query execution mode, such as "oldest". |
| `requested_date` | The target date passed in the request in YYYYMMDD format, or null if omitted. |
| `url` | The target page URL that was evaluated. |

### Notes

- The `date` parameter must be an 8-digit string formatted as YYYYMMDD.
- The `limit` parameter sets the number of snapshots returned, defaulting to 5 and capped at 20.
- Queries only evaluate the exact single page URL provided and do not crawl across subdomains or directories.
- To extract raw text or HTML from a specific snapshot, use [wayback-machine/content](/apis/wayback-machine/content).
- Data comes from Wayback Machine and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wayback-machine/history.json`](../../../catalog/models/wayback-machine/history.json) · Store page: https://www.sandbase.ai/model/wayback-machine/history
