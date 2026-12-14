# Nike Suggestions API: pricing, parameters and code examples

`nike/suggestions` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Autocomplete or popular searches; call before search when the query is uncertain.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/suggestions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/suggestions', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/suggestions", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/suggestions", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/suggestions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | string |  | Text.  |
| `count` | number |  | Count.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |

## Details

The Nike Suggestions API returns query autocomplete recommendations and popular search terms for Nike storefronts. It accepts an optional search query string alongside locale configurations such as country, language, and maximum result count. When called without query text, it provides default trending searches.

### Use cases

- Populate an interactive autocomplete dropdown as users type into a search bar.
- Display trending search terms when a user activates an empty search input.
- Normalize and refine user queries before passing them to catalog search endpoints.
- Analyze consumer query phrasing and trending product keywords over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/suggestions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `country` | string | No | Country. |
| `language` | string | No | Language. |
| `text` | string | No | Text. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 8,
  "country": "US",
  "language": "en",
  "observed_at_ms": 1797167849866,
  "suggestions": [
    {
      "display_text": "gifts",
      "id": "1",
      "search_text": "gifts"
    }
  ],
  "text": ""
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of suggestions requested or returned in the response. |
| `country` | The two-letter country code applied to the search scope. |
| `language` | The two-letter language code used for the suggestions. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the suggestions were generated. |
| `text` | The original query string provided in the request, which is empty if none was passed. |
| `suggestions[]` | List of search term recommendation objects. |
| `suggestions[].id` | Identifier for the suggestion, represented as an integer string or UUID. |
| `suggestions[].display_text` | The readable suggestion label intended for display in user interfaces. |
| `suggestions[].search_text` | The exact search query string associated with the suggestion. |

### Notes

- Sending an empty or omitted text parameter returns current popular search terms for the specified country and language.
- The search_text value from selected suggestions can be passed directly to [nike/search](/apis/nike/search) to query matching items.
- Result quantity is controlled by the count parameter, which accepts integer values and defaults to 8.
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/suggestions.json`](../../../catalog/models/nike/suggestions.json) · Store page: https://www.sandbase.ai/model/nike/suggestions
