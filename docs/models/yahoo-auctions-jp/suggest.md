# Yahoo Auctions Japan Suggest API: pricing, parameters and code examples

`yahoo-auctions-jp/suggest` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Before search when the exact Japanese term is unknown; an unknown prefix legitimately returns no keywords.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/suggest", "query": "nikon f3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-auctions-jp/suggest', {'query': 'nikon f3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("yahoo-auctions-jp/suggest", {
  "query": "nikon f3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "yahoo-auctions-jp/suggest", sandbase.Params{
	"query": "nikon f3",
})
```

Same call via the path form: `POST /v1/api/yahoo-auctions-jp/suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Query.  |

## Details

The Yahoo Auctions Japan Suggest API returns keyword and category completions based on a partial search prefix. It requires a single `query` string, which can be formatted in Latin characters or Japanese script. Use this endpoint to discover marketplace-standard terminology before querying auction listings.

### Use cases

- Populate real-time autocomplete suggestions in a marketplace search bar.
- Convert Latin product names and model numbers into standard Japanese search phrases.
- Expand broad search terms into specific product variants and model designations.
- Validate search inputs before executing full listing queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "nikon f3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [],
  "count": 10,
  "keywords": [
    "nikon f3p"
  ],
  "observed_at_ms": 1797167730577,
  "query": "nikon f3"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories` | List of suggested category objects related to the input query. |
| `count` | Total number of keyword completions returned in the response. |
| `keywords[]` | Suggested search query string matching the input prefix. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the completion data was captured. |
| `query` | The search prefix string submitted in the request. |

### Notes

- The `query` parameter accepts both Latin text and Japanese characters (kanji, hiragana, and katakana).
- Unrecognized prefixes or terms with no recorded auction traffic return an empty `keywords` array.
- Output keywords can be passed directly as the query parameter to [yahoo-auctions-jp/search](/apis/yahoo-auctions-jp/search) to fetch live items.
- Data comes from Yahoo Auctions Japan and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/suggest.json`](../../../catalog/models/yahoo-auctions-jp/suggest.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/suggest
