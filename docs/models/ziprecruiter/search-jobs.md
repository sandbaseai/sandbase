# ZipRecruiter Search Jobs API: pricing, parameters and code examples

`ziprecruiter/search-jobs` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find job detail URLs and company slugs; pass page=next_page to continue.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/search-jobs", "title": "Software Engineer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/search-jobs', {'title': 'Software Engineer'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/search-jobs", {
  "title": "Software Engineer"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/search-jobs", sandbase.Params{
	"title": "Software Engineer",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/search-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number; 20 cards per page. Use next_page from the previous call.  |
| `title` | string | yes | Job title words, e.g. "software engineer" or "Registered Nurse". Slugified to ZipRecruiter's Title-Case-Hyphenated directory form.  |
| `location` | string |  | US city and two-letter state, "City, ST" (e.g. "Austin, TX", "Los Angeles, CA"). Omit for the national title page.  |
| `posted_within_days` | number |  | Only postings from the last N days (the site's own date filter, days=; its UI offers 1, 5, 10 and 30). With this or min_annual_pay set, the call uses ZipRecruiter's interactive search (/jobs-search) instead of the…  |

## Details

The ZipRecruiter Search Jobs API searches US job postings by title and optional city or state, returning batches of 20 job cards per page. Each result includes identifiers, company information, workplace and employment types, salary estimates, posting timestamps, and URLs. Queries require a job title and can be refined using location, posting recency, and minimum salary criteria.

### Use cases

- Discover job listings and extract job identifiers or URLs to fetch full descriptions via the job detail endpoint.
- Track newly posted roles in specific metropolitan areas by filtering for vacancies posted within the last few days.
- Find company URLs and hiring identifiers to cross-reference with organizational hiring pages.
- Aggregate annualized compensation ranges for specific titles across target geographic markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Austin, TX", "title": "Software Engineer"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location` | string | No | US city and two-letter state, "City, ST" (e.g. "Austin, TX", "Los Angeles, CA"). Omit for the national title page. |
| `page` | number | No | 1-based page number; 20 cards per page. Use next_page from the previous call. |
| `posted_within_days` | number | No | Only postings from the last N days (the site's own date filter, days=; its UI offers 1, 5, 10 and 30). With this or min_annual_pay set, the call uses ZipRecruiter's interactive search (/jobs-search) instead of the directory page. |
| `title` | string | Yes | Job title words, e.g. "software engineer" or "Registered Nurse". Slugified to ZipRecruiter's Title-Case-Hyphenated directory form. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "jobs": [
    {
      "benefits": [],
      "company": {
        "hiring_company_id": "08cf4445",
        "name": "Proto-Town",
        "uuid": null
      },
      "company_url": "https://www.ziprecruiter.com/co/Proto-Town/Jobs",
      "employment_types": [
        "full_time"
      ],
      "is_new": false,
      "jid": "6154592f19d8b6e6",
      "listing_key": "0K-iUg00uOZAd9B5FdtGJw",
      "location": {
        "city": "Lockhart",
        "country_code": "US",
        "display_name": "Lockhart, TX US 78644",
        "state_code": "TX"
      },
      "location_types": [
        "in_person"
      ],
      "pay": {
        "currency": "USD",
        "interval": "year",
        "max": 119500,
        "max_annual": 119500,
        "min": 82700,
        "min_annual": 82700,
        "source": "missing",
        "text": null
      },
      "posted_at_utc": "2026-05-21T19:17:53Z",
      "short_description": "Help us buildout the OS of Proto-Town",
      "title": "Software",
      "updated_at": "2026-12-12T20:14:18.463515093Z",
      "url": "https://www.ziprecruiter.com/c/Proto-Town/Job/Software/-in-Lockhart,TX?jid=6154592f19d8b6e6"
    }
  ],
  "next_page": 2,
  "observed_at_ms": 1797262577477,
  "page": 1,
  "query": {
    "country": "US",
    "location": "Austin, TX",
    "title": "Software Engineer"
  },
  "source_url": "https://www.ziprecruiter.com/Jobs/Software-Engineer/-in-Austin,TX",
  "total_listings": 609
}
```

### Response fields

| Field | Meaning |
|---|---|
| `jobs[].jid` | Unique alphanumeric identifier for the specific job posting. |
| `jobs[].listing_key` | Unique listing key used internally by ZipRecruiter to track the card. |
| `jobs[].company.name` | Name of the organization advertising the position. |
| `jobs[].location.display_name` | Formatted geographic location string, usually including city, state, country code, and sometimes postal code. |
| `jobs[].pay.min_annual` | Estimated or stated minimum annual pay normalized to USD per year. |
| `jobs[].pay.max_annual` | Estimated or stated maximum annual pay normalized to USD per year. |
| `jobs[].posted_at_utc` | Timestamp indicating when the job was posted, in ISO 8601 UTC format. |
| `jobs[].url` | Direct URL to view the job posting details on ZipRecruiter. |
| `next_page` | Page number to provide in the subsequent request to retrieve the next set of 20 results, or null if no further pages exist. |
| `total_listings` | Total number of job listings found that match the search query. |

### Notes

- Results return 20 listings per page; pass the returned `next_page` integer into `page` to advance through the result set.
- Specifying `posted_within_days` or `min_annual_pay` switches the query from standard directory listings to the interactive search engine.
- Sponsored postings are interspersed within the `jobs` array, meaning listing order and composition may change between repeated requests.
- Use identifiers or listing URLs returned here to retrieve complete posting descriptions using [ziprecruiter/job](/apis/ziprecruiter/job), or explore other vacancies by employer using [ziprecruiter/company-jobs](/apis/ziprecruiter/company-jobs).
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/search-jobs.json`](../../../catalog/models/ziprecruiter/search-jobs.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/search-jobs
