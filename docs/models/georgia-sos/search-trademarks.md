# Georgia Corporations Search Trademarks API: pricing, parameters and code examples

`georgia-sos/search-trademarks` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/search-trademarks"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/search-trademarks', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("georgia-sos/search-trademarks", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "georgia-sos/search-trademarks", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/georgia-sos/search-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `match` | string |  | SearchCriteria applied to mark_name.  |
| `mark_name` | string |  | Mark text to search with `match`.  |
| `goods_class` | number |  | Georgia class of goods code (1-52).  |
| `services_class` | number |  | Georgia class of services code (1-8).  |
| `registrant_name` | string |  | Registrant name.  |
| `registration_number` | string |  | e.g. S-9878 or T-10224.  |

## Details

Search Georgia state trademark and service mark registrations (POST /TrademarksSearch) by mark name (Contains / StartsWith / ExactMatch), registrant name, registration number and class of goods (1-52) or services (1-8). Returns the results grid: mark name, registration number (e.g. S-9878, T-10224), mark type (Trademark / Service Mark), class, registrant name, status and the site's internal mark_id. 25 rows per page; the pager is reliable on every page. The mark detail page is session-gated upstream and not retrieved. No match is a valid empty result.

### When to use

To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `goods_class` | number | No | Georgia class of goods code (1-52). |
| `mark_name` | string | No | Mark text to search with `match`. |
| `match` | string | No | SearchCriteria applied to mark_name. |
| `page` | number | No | Page. |
| `registrant_name` | string | No | Registrant name. |
| `registration_number` | string | No | e.g. S-9878 or T-10224. |
| `services_class` | number | No | Georgia class of services code (1-8). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8ab008b1af4b7a0e98d6501898d5fc67cd1d418a239b28d3990ac26aa33d99d7",
      "capability": "entities/search_trademarks",
      "error": {
        "code": "missing_option",
        "message": "entities/search_trademarks requires one of mark_name or registrant_name or registration_number.",
        "status": 400
      },
      "feedbackRef": "apjKJOxqIRB",
      "feedbackToken": "v1.WyI4YWIwMDhiMWFmNGI3YTBlOThkNjUwMTg5OGQ1ZmM2N2NkMWQ0MThhMjM5YjI4ZDM5OTBhYzI2YWEzM2Q5OWQ3IiwiZWNvcnAtc29zLWdhLWdvdiIsImVudGl0aWVzL3NlYXJjaF90cmFkZW1hcmtzIi...",
      "provider": "ecorp-sos-ga-gov"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Georgia Corporations through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-trademarks.json`](../../../catalog/models/georgia-sos/search-trademarks.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-trademarks
