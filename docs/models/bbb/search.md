# BBB Search API: pricing, parameters and code examples

`bbb/search` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Find BBB business profiles by business name or category near a place (US or Canada).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/search", "query": "roofing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/search', {'query': 'roofing'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/search", {
  "query": "roofing"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/search", sandbase.Params{
	"query": "roofing",
})
```

Same call via the path form: `POST /v1/api/bbb/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Results page, 1 to 50 (15 results per page).  |
| `sort` | string |  | Result order.  |
| `query` | string | yes | Business name or category, 1 to 200 characters, e.g. roofing, Comcast, moving company.  |
| `country` | string |  | Which BBB site to search.  |
| `location` | string |  | City and state/province (Austin, TX) or postal code, up to 120 characters. Omit for a nationwide search.  |

## Details

This API searches for Better Business Bureau (BBB) profiles across the United States and Canada by business name or service category. It requires a search query and optional parameters such as location, country, sorting order, and page number. Each request returns a paginated list of up to 15 business entries along with accreditation status, ratings, contact details, and profile URLs.

### Use cases

- Verify BBB accreditation status and letter grades for local service contractors.
- Retrieve official BBB profile URLs to pass into [bbb/profile](/apis/bbb/profile) for detailed company reports.
- Extract local business phone numbers and geographic coordinates within a specific city or postal code.
- Identify related service categories and taxonomy IDs matching a broader industry search term.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "roofing", "location": "Austin, TX", "country": "us"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Business name or category, 1 to 200 characters, e.g. roofing, Comcast, moving company. |
| `location` | string | No | City and state/province (Austin, TX) or postal code, up to 120 characters. Omit for a nationwide search. |
| `country` | string | No | Which BBB site to search. |
| `page` | number | No | Results page, 1 to 50 (15 results per page). |
| `sort` | string | No | Result order. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 15,
  "country": "USA",
  "has_more": true,
  "location": "Austin, TX",
  "observed_at_ms": 1797262224886,
  "page": 1,
  "page_size": 15,
  "query": "roofing",
  "related_categories": [
    {
      "name": "Commercial Roofing",
      "url": "https://www.bbb.org/us/tx/austin/category/commercial-roofing"
    }
  ],
  "results": [
    {
      "accredited": true,
      "address": "108 Wild Basin Rd Suite 250",
      "bbb_id": "0825",
      "bbb_name": "BBB Heart of Texas",
      "business_id": "235975973",
      "categories": [
        {
          "id": "10126-000",
          "name": "Roofing Contractors"
        }
      ],
      "city": "Austin",
      "distance": null,
      "id": "0825_235975973_405674",
      "is_charity": false,
      "latitude": 30.30679702758789,
      "local_report_url": "https://www.bbb.org/us/tx/austin/profile/roofing-contractors/stevan-buren-roofing-windows-and-flooring-0825-235975973/addressId/405674",
      "logo_url": null,
      "longitude": -97.8266830444336,
      "name": "Stevan Buren Roofing, Windows, and Flooring",
      "out_of_business_status": null,
      "phones": [
        "(817) 558-6997"
      ],
      "postal_code": "78746",
      "primary_category": "Roofing Contractors",
      "primary_category_id": "10126-000",
      "profile_url": "https://www.bbb.org/us/tx/cleburne/profile/roofing-contractors/stevan-buren-roofing-windows-and-flooring-0825-235975973",
      "rating": "A+",
      "rating_score": 97,
      "service_areas_summary": [
        "Aledo, TX"
      ],
      "state": "TX"
    }
  ],
  "sort": "Relevance",
  "source_url": "https://www.bbb.org/search?find_country=USA&find_text=roofing&find_loc=Austin%2C+TX&page=1",
  "total_pages": 15,
  "total_results": 5503
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | The registered legal or operating name of the business entity. |
| `results[].accredited` | Boolean flag indicating whether the business meets BBB accreditation standards. |
| `results[].rating` | The letter grade assigned by the BBB, such as 'A+'. |
| `results[].rating_score` | The numeric score underlying the BBB letter grade on a scale up to 100. |
| `results[].profile_url` | The canonical URL to the business's full profile page on bbb.org. |
| `results[].phones[]` | A contact telephone number formatted with area code and local digits. |
| `results[].categories[].id` | The BBB internal identifier code for an assigned business classification. |
| `results[].latitude` | Geographic latitude coordinate in decimal degrees for the business location. |
| `total_results` | Total count of matching businesses found across all search pages. |
| `has_more` | Boolean indicating whether subsequent pages of results exist beyond the current page. |

### Notes

- Results return up to 15 items per page, and the `page` parameter supports values from 1 to 50.
- BBB query matching is fuzzy, so compare the returned `results[].name` against your target business to verify precision.
- Address fields like `results[].address` may be null when businesses do not list a public storefront.
- Use the returned `results[].profile_url` or identifiers with [bbb/profile](/apis/bbb/profile) or [bbb/reviews](/apis/bbb/reviews) to fetch in-depth company histories and customer feedback.
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/search.json`](../../../catalog/models/bbb/search.json) · Store page: https://www.sandbase.ai/model/bbb/search
