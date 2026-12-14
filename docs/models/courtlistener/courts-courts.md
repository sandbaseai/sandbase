# CourtListener Courts API: pricing, parameters and code examples

`courtlistener/courts-courts` · data API · CourtListener · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List the courts CourtListener indexes, with their ids for the court filter of the search functions.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/courts-courts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('courtlistener/courts-courts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("courtlistener/courts-courts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "courtlistener/courts-courts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/courtlistener/courts-courts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `in_use` | boolean |  | Only courts CourtListener currently collects; set false to include historical courts.  |
| `jurisdiction` | string |  | Jurisdiction.  |

## Details

This API returns court records indexed by CourtListener, including unique court identifiers, names, jurisdiction codes, and collection coverage details. It accepts optional filter parameters such as jurisdiction type, active collection status, and page number. All inputs are optional.

### Use cases

- Look up court identifiers to filter queries in search endpoints like opinion or docket searches.
- Filter court registries by specific jurisdiction codes such as federal appellate or state supreme courts.
- Verify whether CourtListener currently maintains active scraping for opinions or oral arguments at a given court.
- Retrieve historical court records and operational date ranges for legal system mapping.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/courtlistener/courts-courts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `in_use` | boolean | No | Only courts CourtListener currently collects; set false to include historical courts. |
| `jurisdiction` | string | No | Jurisdiction. |
| `page` | number | No | Page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 482,
  "courts": [
    {
      "appeals_to": [],
      "citation_string": "SCOTUS",
      "court_id": "scotus",
      "end_date": null,
      "full_name": "Supreme Court of the United States",
      "has_opinion_scraper": true,
      "has_oral_argument_scraper": true,
      "in_use": true,
      "jurisdiction": "F",
      "pacer_court_id": null,
      "parent_court": null,
      "short_name": "Supreme Court",
      "source_url": "https://www.courtlistener.com/api/rest/v4/courts/scotus/",
      "start_date": "1789-09-24",
      "website": "http://supremecourt.gov/"
    }
  ],
  "next_page": 2,
  "observed_at_ms": 1797167786197,
  "previous_page": null,
  "returned": 20,
  "source_url": "https://www.courtlistener.com/api/rest/v4/courts/?in_use=true&format=json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of courts matching the requested filter criteria. |
| `next_page` | The page number for the next page of results, or null if on the last page. |
| `courts[].court_id` | The unique slug identifier for the court used as a filter parameter in CourtListener search APIs. |
| `courts[].full_name` | The formal full name of the court. |
| `courts[].short_name` | The commonly used short name or abbreviation for the court. |
| `courts[].citation_string` | The standard legal citation abbreviation used to reference the court. |
| `courts[].jurisdiction` | The jurisdiction code of the court, such as 'F' for federal appellate or 'FD' for federal district. |
| `courts[].in_use` | Boolean flag indicating whether CourtListener currently indexes and collects records from this court. |
| `courts[].start_date` | The founding date of the court formatted as YYYY-MM-DD, or null if unknown. |
| `courts[].pacer_court_id` | The numeric PACER identifier assigned to the court, or null if not applicable. |

### Notes

- Results are paginated in batches of 20 courts, navigable using the 'page' parameter and tracked by 'next_page' and 'previous_page'.
- Jurisdiction codes include 'S' (state supreme), 'SA' (state appellate), 'ST' (state trial), 'F' (federal appellate), 'FD' (federal district), and 'FB' (federal bankruptcy).
- Set 'in_use' to false in requests to return inactive or historical courts that are no longer operational.
- Court IDs found in 'courts[].court_id' can be passed to court filters in [courtlistener/opinions-search-opinions](/apis/courtlistener/opinions-search-opinions) and [courtlistener/dockets-search-dockets](/apis/courtlistener/dockets-search-dockets).
- Data comes from CourtListener and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/courtlistener/courts-courts.json`](../../../catalog/models/courtlistener/courts-courts.json) · Store page: https://www.sandbase.ai/model/courtlistener/courts-courts
