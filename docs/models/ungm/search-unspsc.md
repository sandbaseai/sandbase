# UNGM Search Unspsc API: pricing, parameters and code examples

`ungm/search-unspsc` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To turn a product or service keyword (`solar`, `vaccines`, `consulting`) into UNSPSC node ids before filtering search_notices.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ungm/search-unspsc", "query": "solar"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ungm/search-unspsc', {'query': 'solar'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ungm/search-unspsc", {
  "query": "solar"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ungm/search-unspsc", sandbase.Params{
	"query": "solar",
})
```

Same call via the path form: `POST /v1/api/ungm/search-unspsc` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Keyword matched against UNSPSC category titles and codes.  |

## Details

Search the UNSPSC category taxonomy UNGM uses to classify notices and awards, by keyword. Returns the matching categories with their UNGM node ids (the value search_notices takes in `unspsc_ids`), UNSPSC codes, titles, depth and whether each row is a match or an ancestor shown for context.

### When to use

To turn a product or service keyword (`solar`, `vaccines`, `consulting`) into UNSPSC node ids before filtering search_notices. Only rows with `selectable: true` (family level and below) can be used as filters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ungm/search-unspsc" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "solar"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword matched against UNSPSC category titles and codes. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 42,
  "match_count": 12,
  "observed_at_ms": 1797168230660,
  "query": "solar",
  "records": [
    {
      "code": "B",
      "depth": 0,
      "is_match": false,
      "node_id": 101,
      "selectable": false,
      "title": "Industrial Equipment & Tools"
    }
  ],
  "source_url": "https://www.ungm.org/UNSPSC/Search"
}
```

### Notes

- Data comes from UNGM through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/search-unspsc.json`](../../../catalog/models/ungm/search-unspsc.json) · Store page: https://www.sandbase.ai/model/ungm/search-unspsc
