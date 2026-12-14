# ZipRecruiter Company Jobs API: pricing, parameters and code examples

`ziprecruiter/company-jobs` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_jobs, with the company slug from a card's company_url (e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/company-jobs", "company_slug": "Walmart", "location": "Austin, TX"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/company-jobs', {'company_slug': 'Walmart', 'location': 'Austin, TX'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/company-jobs", {
  "company_slug": "Walmart",
  "location": "Austin, TX"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/company-jobs", sandbase.Params{
	"company_slug": "Walmart",
	"location": "Austin, TX",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `location` | string | yes | US city and two-letter state, "City, ST".  |
| `company_slug` | string | yes | Company slug as it appears in /co/<slug>/Jobs, e.g. YO-AI-Labs. Pattern: ^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$.  |
| `radius_miles` | number |  | Search radius around the city in miles (site default 25).  |

## Details

The ZipRecruiter Company Jobs API returns a single page of up to 20 open job listings for a specified employer near a target US city, along with the total count of matching listings found on the platform. It requires a company slug and a location string formatted as 'City, ST', with an optional search radius in miles.

### Use cases

- Retrieve open positions for a target employer within a specific metro area.
- Monitor localized hiring volume and position availability for specific corporate competitors.
- Extract compensation ranges and employment types for roles posted by an organization in a region.
- Fetch direct application links and job IDs for specific company locations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_slug": "Walmart", "location": "Austin, TX"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_slug` | string | Yes | Company slug as it appears in /co/<slug>/Jobs, e.g. YO-AI-Labs. Pattern: ^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$. |
| `location` | string | Yes | US city and two-letter state, "City, ST". |
| `radius_miles` | number | No | Search radius around the city in miles (site default 25). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": {
    "name": "Walmart",
    "slug": "Walmart",
    "uuid": "Wio4XkVdCOdL/Xhqr3db4wXWOQk="
  },
  "jobs": [
    {
      "benefits": [
        "medical"
      ],
      "company": {
        "hiring_company_id": null,
        "name": "Walmart",
        "uuid": "Wio4XkVdCOdL/Xhqr3db4wXWOQk="
      },
      "company_url": "https://www.ziprecruiter.com/co/Walmart/Jobs",
      "employment_types": [
        "part_time"
      ],
      "is_new": false,
      "jid": "4cb523442d8f78ab",
      "listing_key": "EG_-eyfQY8txIGG6o1mv1A",
      "location": {
        "city": "Austin",
        "country_code": "US",
        "display_name": "Austin, TX US 78753",
        "state_code": "TX"
      },
      "location_types": [
        "in_person"
      ],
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
      "short_description": "Opening, Morning, Mid-Shift, Closing Location Walmart Supercenter #1185 1030 NORWOOD PARK BLVD, AUSTIN, TX, 78753, US Job Overview Stocking associates are fo...",
      "title": "Stocking Team Associate",
      "updated_at": "2026-12-13T20:10:50.975355528Z",
      "url": "https://www.ziprecruiter.com/c/Walmart/Job/Stocking-Team-Associate/-in-Austin,TX?jid=4cb523442d8f78ab"
    }
  ],
  "location": "Austin, TX",
  "observed_at_ms": 1797262577843,
  "radius_miles": 25,
  "source_url": "https://www.ziprecruiter.com/co/Walmart/Jobs/-in-Austin,TX?uuid=&radius=25",
  "total_listings": 132
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company.name` | Display name of the employer. |
| `company.slug` | URL slug identifying the employer on ZipRecruiter. |
| `total_listings` | Total number of job listings matching the company and location search criteria. |
| `jobs[].jid` | Unique job identifier string for the listing. |
| `jobs[].title` | Job title as listed by the employer. |
| `jobs[].employment_types[]` | Work schedule classification, such as 'full_time' or 'part_time'. |
| `jobs[].pay.min_annual` | Calculated or stated minimum annual compensation in USD. |
| `jobs[].location.display_name` | Formatted location string containing the city, state code, country, and postal code. |
| `jobs[].posted_at_utc` | Timestamp indicating when the job was posted, formatted in ISO 8601 UTC. |

### Notes

- The `company_slug` must follow the pattern `^[A-Za-z0-9][A-Za-z0-9._()'&,-]*$` and can be retrieved from job cards returned by [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs).
- The `location` parameter must be formatted as 'City, ST' (for example, 'Austin, TX'), and `radius_miles` defaults to 25 if omitted.
- Responses are capped at a single page containing up to 20 job cards, even when `total_listings` indicates higher matching totals.
- Full details for individual postings can be queried using the `jobs[].jid` value with [ziprecruiter/job](/apis/ziprecruiter/job).
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/company-jobs.json`](../../../catalog/models/ziprecruiter/company-jobs.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/company-jobs
