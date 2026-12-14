# Florida Sunbiz Search API: pricing, parameters and code examples

`sunbiz/search` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Browse the official alphabetical entity name list from a query.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Florida Sunbiz Search API retrieves a slice of the official Florida Division of Corporations alphabetical entity index based on a search term. It accepts an initial search query and an optional cursor token to step through alphabetical results, returning entity names, document numbers, and registration statuses. This endpoint returns nearby alphabetical entries, historical filings, and trademarks rather than strict exact matches.

### Use cases

- Locating Florida business document numbers when only an approximate legal name is known.
- Checking the alphabetical proximity and name availability for proposed Florida business registrations.
- Identifying inactive historical corporate registrations and trademarks sharing similar naming conventions.
- Paginating through alphabetical registry listings to harvest related entity IDs for detailed retrieval via [sunbiz/entity](/apis/sunbiz/entity).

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

### Response fields

| Field | Meaning |
|---|---|
| `next_cursor` | The pagination token URL used as the cursor parameter to request the subsequent page of alphabetical search results. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the registry search results were fetched. |
| `records[]` | A list of entity records located near the search query in Florida's alphabetical registry order. |
| `records[].document_number` | The state-issued unique registration or document identifier assigned to the Florida entity. |
| `records[].name` | The full legal name of the entity or registered mark as cataloged in the state index. |
| `records[].source_url` | The direct URL to the entity detail page on Florida's official Sunbiz portal. |
| `records[].status` | The operational filing status of the entity, such as 'Active' or 'INACT'. |
| `scope` | A textual description clarifying that the returned data represents an alphabetical slice containing trademarks and historical names rather than an exact match list. |
| `source_url` | The source portal URL representing the initial search execution page. |

### Notes

- Pass the value from `next_cursor` into the `cursor` request parameter along with the original `query` to paginate through subsequent alphabetical entries.
- Results return items ordered alphabetically from the query point onward; queries do not restrict results to exact matches and may return nearby inactive names or trademarks.
- To look up comprehensive filing information for a specific record found in the results, pass the `records[].document_number` to [sunbiz/entity](/apis/sunbiz/entity).
- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/search.json`](../../../catalog/models/sunbiz/search.json) · Store page: https://www.sandbase.ai/model/sunbiz/search
