# UNGM Search Unspsc API: pricing, parameters and code examples

`ungm/search-unspsc` · data API · UN Global Marketplace · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To turn a product or service keyword (`solar`, `vaccines`, `consulting`) into UNSPSC node ids before filtering search_notices.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The UNGM Search Unspsc API searches the United Nations Global Marketplace UNSPSC taxonomy using keyword queries. It returns matching commodity and service categories along with their hierarchical context, UNSPSC codes, and UNGM node identifiers. A single string query parameter is required.

### Use cases

- Translate product keywords like 'solar' or 'medical' into UNGM taxonomy node IDs.
- Retrieve valid category filters to pass into the procurement notice search API.
- Explore the parent-child hierarchy and depth of UNGM-supported UNSPSC classifications.
- Verify whether a specific category node is selectable at the family level or below.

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

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of records returned, including both keyword matches and contextual ancestor categories. |
| `match_count` | Number of categories in the results that directly matched the query string. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the search data was generated. |
| `query` | The search keyword passed in the request. |
| `records[].code` | The standard UNSPSC classification code or group letter identifier. |
| `records[].depth` | The integer depth level in the taxonomy tree, starting at 0 for root or top-level segments. |
| `records[].is_match` | True if the category directly matched the search query, or false if it is an ancestor included for hierarchy context. |
| `records[].node_id` | Internal UNGM integer identifier used as an input filter in notice and award searches. |
| `records[].selectable` | True if the node can be used as an active search filter; false for broad, non-selectable parent tiers. |
| `records[].title` | The descriptive text name of the UNSPSC category. |

### Notes

- Only records with `selectable: true` can be supplied to the `unspsc_ids` parameter in [ungm/search-notices](/apis/ungm/search-notices).
- Results include ancestor nodes with `is_match: false` to retain the taxonomy hierarchy leading to the matched item.
- If no category matches the search term, `match_count` is 0 and `records` will be empty.
- Data comes from UNGM and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ungm/search-unspsc.json`](../../../catalog/models/ungm/search-unspsc.json) · Store page: https://www.sandbase.ai/model/ungm/search-unspsc
