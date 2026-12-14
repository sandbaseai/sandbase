# Georgia Corporations Search Trademarks API: pricing, parameters and code examples

`georgia-sos/search-trademarks` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API queries the Georgia Secretary of State trademark and service mark registry. It returns trademark records including registration numbers, mark types, classification codes, registrant names, and active statuses. Searches can be filtered by mark text, matching mode, registrant name, registration number, or classification codes.

### Use cases

- Verify if a specific trademark or service mark is registered at the state level in Georgia.
- Check existing brand names against registered marks to avoid regional trademark infringement.
- Audit all state trademarks and service marks held under a particular entity or registrant name.
- Screen state-registered marks within specific goods classes (1-52) or service classes (1-8).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mark_name": "PEACH BOWL", "match": "contains"}'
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
  "observed_at_ms": 1797262516713,
  "page": 1,
  "results": [
    {
      "class": "8",
      "mark_id": "46088",
      "mark_name": "\"PEACH BOWL & DESIGN\"",
      "mark_type": "Service Mark",
      "registrant_name": "PEACH BOWL,INC.",
      "registration_number": "S-8603",
      "status": "Inactive"
    }
  ],
  "source_url": "https://ecorp.sos.ga.gov/TrademarksSearch",
  "total_pages": 1,
  "total_records": 4
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the search was executed. |
| `page` | Current page number of the paginated results. |
| `total_pages` | Total number of available pages for the current search query. |
| `total_records` | Total count of mark records matching the search criteria. |
| `results[].mark_id` | Internal database identifier assigned to the mark record. |
| `results[].mark_name` | Name or text description of the registered mark, including design designations if applicable. |
| `results[].mark_type` | Classification of the mark type, such as 'Trademark' or 'Service Mark'. |
| `results[].registration_number` | State registration number, prefixed with 'S-' for service marks or 'T-' for trademarks. |
| `results[].class` | Class code assigned to the mark, covering goods (1-52) or services (1-8). |
| `results[].registrant_name` | Legal name of the entity or individual holding the registration. |

### Notes

- This endpoint searches Georgia state registrations only; it does not query federal USPTO marks.
- Results return up to 25 records per page, and queries yielding no matches return an empty `results` array with 0 `total_records`.
- To look up entity details for business registrants, refer to [georgia-sos/search-businesses](/apis/georgia-sos/search-businesses).
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-trademarks.json`](../../../catalog/models/georgia-sos/search-trademarks.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-trademarks
