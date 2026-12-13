# Wayback Machine History API: pricing, parameters and code examples

`wayback-machine/history` · data API · Internet Archive · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties.

## Pricing

- **$0.01 per call** (USD)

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

Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties. One page, not a domain crawl. Replay may redirect.

### When to use

Oldest indexed snapshots (default 5, maximum 20), or the snapshot closest to midnight UTC on date YYYYMMDD; earlier wins ties. One page, not a domain crawl. Replay may redirect.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_years": [
    2024
  ],
  "captures": [
    {
      "archive_url": "https://web.archive.org/web/20240413234824/https://firecrawl.dev/",
      "status": 200,
      "timestamp": "20240413234824"
    }
  ],
  "exact_date_match": null,
  "mode": "oldest",
  "requested_date": null,
  "url": "https://firecrawl.dev/"
}
```

### Notes

- Data comes from Wayback Machine through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wayback-machine/history.json`](../../../catalog/models/wayback-machine/history.json) · Store page: https://www.sandbase.ai/model/wayback-machine/history
