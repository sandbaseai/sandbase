# ZipRecruiter Job API: pricing, parameters and code examples

`ziprecruiter/job` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_jobs or company_jobs, with a card's url.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/job", "url": "https://www.ziprecruiter.com/c/Walmart/Job/Associate/-in-Austin,TX?jid=4cb523442d8f78ab"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/job', {'url': 'https://www.ziprecruiter.com/c/Walmart/Job/Associate/-in-Austin,TX?jid=4cb523442d8f78ab'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/job", {
  "url": "https://www.ziprecruiter.com/c/Walmart/Job/Associate/-in-Austin,TX?jid=4cb523442d8f78ab"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/job", sandbase.Params{
	"url": "https://www.ziprecruiter.com/c/Walmart/Job/Associate/-in-Austin,TX?jid=4cb523442d8f78ab",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>.  |

## Details

The ZipRecruiter Job API retrieves complete details for a single job posting using its ZipRecruiter detail page URL. It extracts structured information including employer metadata, compensation ranges, full HTML job descriptions, standardized O*NET occupational classifications, and apply routing details.

### Use cases

- Retrieve complete job descriptions and application links for postings discovered via [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs).
- Extract structured employer metadata and compensation ranges from individual job listings.
- Monitor listing status to verify if a specific job remains active or has expired.
- Standardize job classifications across listings using provided O*NET occupational taxonomy codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ziprecruiter.com/c/Walmart/Job/Associate/-in-Austin,TX?jid=4cb523442d8f78ab"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | ZipRecruiter job detail URL: https://www.ziprecruiter.com/c/<Company>/Job/<Title>/-in-<City>,<ST>?jid=<16 hex>. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "apply": {
    "destination": "EXTERNAL",
    "direct_apply": null,
    "type": "OPEN_EXTERNAL"
  },
  "benefits": [
    "medical"
  ],
  "company": {
    "hiring_company_id": null,
    "hq_location": "Bentonville, AR, US",
    "industries": [
      "Retail"
    ],
    "logo_url": "https://www.ziprecruiter.com/svc/fotomat/public-nosensitive-ziprecruiter-logos/company/ad7340fd.png",
    "name": "Walmart",
    "size": "10000+ Employees",
    "url": "https://www.ziprecruiter.com/co/Walmart/Jobs",
    "uuid": "Wio4XkVdCOdL/Xhqr3db4wXWOQk=",
    "website": "http://walmart.com/"
  },
  "date_posted": "2026-12-12T08:00:00Z",
  "description_html": "Hourly Wage: <b>$15 - $28 per/hour</b>\n<br>\n *The actual hourly rate will equal or exceed the required minimum wage applicable to the job location. \n<br>\n<br...",
  "employment_types": [
    "full_time"
  ],
  "industry": "Retail",
  "is_active": true,
  "jid": "4cb523442d8f78ab",
  "listing_key": "fzQ0QArtiIWxvH2jkMnZiQ",
  "location": {
    "city": "Austin",
    "country_code": "US",
    "display_name": "Austin, TX US 78717",
    "state_code": "TX"
  },
  "location_type": null,
  "location_types": [
    "in_person"
  ],
  "observed_at_ms": 1797265826171,
  "occupational_category": "43-5081.01: Stock Clerks, Sales Floor",
  "pay": {
    "currency": "USD",
    "interval": "hour",
    "max": 28,
    "max_annual": 56000,
    "min": 15,
    "min_annual": 30000,
    "source": "provided",
    "text": "$15 - $28/hr"
  },
  "posted_at_utc": "2024-07-25T21:26:50Z",
  "title": "Stocking Team Associate",
  "url": "https://www.ziprecruiter.com/c/Walmart/Job/Stocking-Team-Associate/-in-Austin,TX?jid=4cb523442d8f78ab",
  "valid_through": "2027-01-13"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `jid` | The unique 16-character hexadecimal identifier for the ZipRecruiter job posting. |
| `title` | The official job title published on the listing. |
| `is_active` | Boolean flag indicating whether the job listing is currently active and open for applications. |
| `company.name` | The display name of the employer advertising the position. |
| `company.size` | The reported employee headcount bracket for the hiring organization. |
| `pay.min` | The lower bound of the compensation range expressed in the specified pay.interval unit. |
| `pay.max_annual` | The calculated maximum annualized compensation figure in the specified currency. |
| `occupational_category` | The standardized O*NET job code and classification title assigned to the role. |
| `description_html` | The raw HTML string containing the full job description and requirements. |
| `valid_through` | The ISO 8601 date marking when the posting is scheduled to expire. |

### Notes

- The input url must match the standard ZipRecruiter job path structure containing a valid 16-character hexadecimal jid query parameter.
- This endpoint processes a single listing per request and does not use pagination.
- URLs can be sourced directly from discovery endpoints like [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs) or [ziprecruiter/company-jobs](/apis/ziprecruiter/company-jobs).
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/job.json`](../../../catalog/models/ziprecruiter/job.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/job
