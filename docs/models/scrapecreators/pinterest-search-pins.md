# ScrapeCreators Pinterest Search Pins API: pricing, parameters and code examples

`scrapecreators/pinterest-search-pins` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link, domain, board info, and pinner details.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/pinterest-search-pins", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/pinterest-search-pins', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/pinterest-search-pins", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/pinterest-search-pins", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/pinterest-search-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `query` | string | yes | Search query.  |
| `cursor` | string |  | Cursor.  |

## Details

A list under pins, one row per item. The response also carries success, cursor. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link, domain, board info, and pinner details. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/pinterest-search-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query. |
| `cursor` | string | No | Cursor. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "pins": [
    {
      "id": "<id>",
      "url": "<url>",
      "description": "<description>",
      "created_at": "<created_at>",
      "pinner": {},
      "images": {}
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/pinterest-search-pins.json`](../../../catalog/models/scrapecreators/pinterest-search-pins.json) · Store page: https://www.sandbase.ai/model/scrapecreators/pinterest-search-pins
