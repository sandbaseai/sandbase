# Discogs Label Releases API: pricing, parameters and code examples

`discogs/label-releases` · data API · Discogs · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

A label's catalog, one page at a time: one row per catalog number, shown by its first release, with artist, title, format and year, in catalog-number order.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discogs/label-releases", "label_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('discogs/label-releases', {'label_id': '1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("discogs/label-releases", {
  "label_id": "1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "discogs/label-releases", sandbase.Params{
	"label_id": "1",
})
```

Same call via the path form: `POST /v1/api/discogs/label-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Result page, 1-based.  |
| `label_id` | string | yes | Discogs label ID.  |
| `per_page` | number |  | Results per page, 1 to 100.  |

## Details

A label's catalog, one page at a time: one row per catalog number, shown by its first release, with artist, title, format and year, in catalog-number order.

### When to use

A label's catalog, one page at a time: one row per catalog number, shown by its first release, with artist, title, format and year, in catalog-number order.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/discogs/label-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"label_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `label_id` | string | Yes | Discogs label ID. |
| `page` | number | No | Result page, 1-based. |
| `per_page` | number | No | Results per page, 1 to 100. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "label_id": 1,
  "observed_at_ms": 1796222400000,
  "pagination": {
    "next_page": 2,
    "page": 1,
    "pages": 72,
    "per_page": 5,
    "total": 360
  },
  "releases": [
    {
      "artist": "Innerzone Orchestra",
      "catno": "546 137-2",
      "format": "CD, Album, Partially Mixed",
      "id": 9922,
      "resource_url": null,
      "status": null,
      "thumbnail_url": "https://i.discogs.com/n_7W1bv8m1_h8yLXtfiBUD_mmUqqtX-RydX6G5zpYC0/rs:fit/g:sm/q:40/h:300/w:300/czM6Ly9kaXNjb2dz/LWRhdGFiYXNlLWlt/YWdlcy9SLTk5MjIt/MTIyMDE4Njc...",
      "title": "Programmed",
      "url": "https://www.discogs.com/release/9922-Innerzone-Orchestra-Programmed",
      "year": 1999
    }
  ],
  "source_url": "https://www.discogs.com/service/catalog/api/graphql?operationName=LabelReleases2&variables=%7B%22countries%22%3A%5B%5D%2C%22discogsId%22%3A1%2C%22formats%22%..."
}
```

### Notes

- Data comes from Discogs through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/discogs/label-releases.json`](../../../catalog/models/discogs/label-releases.json) · Store page: https://www.sandbase.ai/model/discogs/label-releases
