# Georgia Corporations Search Service of Process API: pricing, parameters and code examples

`georgia-sos/search-service-of-process` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To find lawsuits served on the Secretary of State as agent for a Georgia entity, by defendant or plaintiff name.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/search-service-of-process", "query": "Delta Air Lines"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/search-service-of-process', {'query': 'Delta Air Lines'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("georgia-sos/search-service-of-process", {
  "query": "Delta Air Lines"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "georgia-sos/search-service-of-process", sandbase.Params{
	"query": "Delta Air Lines",
})
```

Same call via the path form: `POST /v1/api/georgia-sos/search-service-of-process` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based results page, 25 rows per page.  |
| `match` | string |  | Match.  |
| `query` | string | yes | Query.  |
| `search_type` | string |  | Search type.  |

## Details

Search the Georgia Secretary of State service-of-process register (POST /SOPSearch) by defendant name, plaintiff name, civil action number or SOP registration number, with Contains / StartsWith / ExactMatch. Returns the results grid: defendant name, SOP control number (e.g. SOP-23073862), filing type, date filed, plaintiff name, case caption, civil action number, court, statutory authority and the site's internal sop_id. 25 rows per page. The SOP detail page is session-gated upstream and not retrieved. No match is a valid empty result.

### When to use

To find lawsuits served on the Secretary of State as agent for a Georgia entity, by defendant or plaintiff name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/search-service-of-process" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Delta Air Lines"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `match` | string | No | Match. |
| `page` | number | No | 1-based results page, 25 rows per page. |
| `query` | string | Yes | Query. |
| `search_type` | string | No | Search type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "match": "contains",
  "observed_at_ms": 1797167798499,
  "page": 1,
  "query": "Delta Air Lines",
  "results": [
    {
      "case": "Abraham Genuth vs. Delta Air Lines",
      "civil_action_number": "22MS171417",
      "control_number": "SOP-23073862",
      "court": "Magistrate Court Of Fulton County",
      "date_filed": "2023-03-31",
      "defendant_name": "Delta Air Lines",
      "filing_type": "Service of Process",
      "plaintiff_name": "Abraham Genuth",
      "sop_id": "3915360",
      "statutory_authority": "O.C.G.A. § 9-11-4(e)(1)"
    }
  ],
  "search_type": "defendant_name",
  "source_url": "https://ecorp.sos.ga.gov/SOPSearch",
  "total_pages": 1,
  "total_records": 2
}
```

### Notes

- Data comes from Georgia Corporations through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-service-of-process.json`](../../../catalog/models/georgia-sos/search-service-of-process.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-service-of-process
