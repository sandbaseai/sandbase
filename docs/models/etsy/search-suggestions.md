# Etsy Search Suggestions API: pricing, parameters and code examples

`etsy/search-suggestions` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Expand or normalize a shopping query before looking for listings elsewhere.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/search-suggestions", "query": "ceramic mug"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/search-suggestions', {'query': 'ceramic mug'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/search-suggestions", {
  "query": "ceramic mug"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/search-suggestions", sandbase.Params{
	"query": "ceramic mug",
})
```

Same call via the path form: `POST /v1/api/etsy/search-suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search text; must contain a non-whitespace character.  |

## Details

The Etsy Search Suggestions API returns query completion suggestions and simplified keyword tokens based on an input search phrase. It requires a single `query` parameter containing at least one non-whitespace character. The response includes text recommendations and target search URLs rather than individual product listings.

### Use cases

- Populating real-time autocomplete suggestions in an e-commerce search bar.
- Expanding single-keyword queries into high-intent multi-word search phrases.
- Extracting simplified search tokens to normalize user input across search systems.
- Constructing direct search links to Etsy for suggested product queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/search-suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "ceramic mug"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search text; must contain a non-whitespace character. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 11,
  "observed_at_ms": 1797150546602,
  "query": "ceramic mug",
  "simplified_queries": [
    "ceramic"
  ],
  "suggestions": [
    {
      "categories": [],
      "query": "ceramic mug",
      "search_url": "https://www.etsy.com/search?q=ceramic+mug"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of suggestion items returned in the response array. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the suggestion data was captured. |
| `query` | The exact search string submitted in the request. |
| `simplified_queries[]` | An individual normalized token or word derived by Etsy from the submitted query. |
| `suggestions[]` | An entry containing a suggested query string and its corresponding search URL. |
| `suggestions[].query` | The completed query string recommended for search. |
| `suggestions[].search_url` | The full Etsy web URL to execute a search for the suggested query. |

### Notes

- The request must include a `query` parameter with at least one non-whitespace character.
- This endpoint does not provide listing details or catalog search results; use [etsy/listing](/apis/etsy/listing) or [etsy/similar-listings](/apis/etsy/similar-listings) to fetch item data.
- Responses return a fixed list of suggestions without cursor or offset pagination.
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/search-suggestions.json`](../../../catalog/models/etsy/search-suggestions.json) · Store page: https://www.sandbase.ai/model/etsy/search-suggestions
