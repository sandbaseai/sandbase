# Florida Sunbiz Search API: pricing, parameters and code examples

`sunbiz/search` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Browse the official alphabetical entity name list from a query.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/search", "query": "Priority One Signs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/search', {'query': 'Priority One Signs'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sunbiz/search", {
  "query": "Priority One Signs"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sunbiz/search", sandbase.Params{
	"query": "Priority One Signs",
})
```

Same call via the path form: `POST /v1/api/sunbiz/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Query.  |
| `cursor` | string |  | Unmodified next_cursor from the preceding response; retain the original query.  |

## Details

Browse the official alphabetical entity name list from a query. Results can include nearby names, historical registrations and trademarks, not exact matches. Follow next_cursor for the next source page.

### When to use

Browse the official alphabetical entity name list from a query. Results can include nearby names, historical registrations and trademarks, not exact matches. Follow next_cursor for the next source page.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Priority One Signs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Unmodified next_cursor from the preceding response; retain the original query. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_cursor": "https://search.sunbiz.org/Inquiry/CorporationSearch/SearchResults?InquiryType=EntityName&inquiryDirectionType=ForwardList&searchNameOrder=PRIORITYONEUSAINVES...",
  "observed_at_ms": 1797168213436,
  "records": [
    {
      "document_number": "L21000339412",
      "name": "PRIORITY ONE SOLUTIONS LLC",
      "source_url": "https://search.sunbiz.org/Inquiry/CorporationSearch/SearchResultDetail?inquirytype=EntityName&directionType=Initial&searchNameOrder=PRIORITYONESOLUTIONS%20L2...",
      "status": "Active"
    }
  ],
  "scope": "One source-ordered entity-name list, including trademarks and historical names; not an exhaustive exact-name result set.",
  "source_url": "https://search.sunbiz.org/Inquiry/CorporationSearch/SearchResults/EntityName/Priority%20One%20Signs/Page1?searchNameOrder=PRIORITYONESIGNS"
}
```

### Notes

- Data comes from Florida Sunbiz through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/search.json`](../../../catalog/models/sunbiz/search.json) · Store page: https://www.sandbase.ai/model/sunbiz/search
