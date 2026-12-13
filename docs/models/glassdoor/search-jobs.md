# Glassdoor Search Jobs API: pricing, parameters and code examples

`glassdoor/search-jobs` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here for job discovery and employer comparison by hiring activity.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/search-jobs", "keyword": "data analyst"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/search-jobs', {'keyword': 'data analyst'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("glassdoor/search-jobs", {
  "keyword": "data analyst"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "glassdoor/search-jobs", sandbase.Params{
	"keyword": "data analyst",
})
```

Same call via the path form: `POST /v1/api/glassdoor/search-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Result order: the site's relevance (default), newest first (date_desc) or oldest first (date_asc).  |
| `cursor` | string |  | next_cursor from the previous page of the same search. Pass it with the same keyword, location and filters.  |
| `keyword` | string | yes | Job title or keywords, e.g. "data analyst" or "registered nurse" (the site's sc.keyword). Must contain a letter or digit.  |
| `seniority` | string |  | Seniority level (seniorityType).  |
| `min_rating` | number |  | Minimum employer overall rating, 1 to 4 stars (minRating).  |
| `min_salary` | number |  | Annual pay floor in USD (minSalary); the site's UI steps are 40000 to 180000 by 20000, other values are passed through as given.  |
| `employer_id` | number |  | Only jobs from this Glassdoor employer id (companyId; id from suggest_employers, e.g. 9079 for Google).  |
| `industry_id` | number |  | Glassdoor industry id (industryNId) as listed in the site's industry filter.  |
| `location_id` | number |  | Glassdoor location id (location_id from suggest_locations, e.g. 1132348 for New York, NY; 428 for New York State; 1 for the United States). Omit to search the whole United States.  |
| `remote_only` | boolean |  | Only remote jobs (remoteWorkType=1).  |
| `radius_miles` | number |  | Search radius around a city location in miles (radius). The site's default is 50 for a city; 0 means the exact location only.  |
| `employer_size` | number |  | Employer size band (employerSizes): 1 = 1-50, 2 = 51-200, 3 = 201-500, 4 = 501-1000, 5 = 1001+ employees.  |
| `location_type` | string |  | Kind of location_id as Glassdoor codes it (location_type from suggest_locations): C city, S state, N country. Default C.  |
| `easy_apply_only` | boolean |  | Only jobs that take Glassdoor's Easy Apply (applicationType=1).  |
| `posted_within_days` | number |  | Only jobs posted within the last N days (the site's fromAge filter; its UI offers 1, 3, 7, 14 and 30).  |

## Details

Search Glassdoor US jobs by keyword, optionally within a Glassdoor location (location_id + location_type from suggest_locations; omitted means the whole United States), one page of up to 30 job cards: listing id, title, employer (id, name, short name, overall rating), job location, pay range (p10/p50/p90 with currency, period and whether the employer stated it or Glassdoor estimated it), posting age in days, Easy Apply and sponsored flags, the job page URL and the search snippet. Also returns the total match count, the filters the site applied (including the default radius) and related job titles. Page 1 comes from the public SEO result page (/Job/jobs.htm names the canonical /Job/<slug>-SRCH_... URL, which is fetched with the filters); next_cursor continues through the job-search BFF (jobSearchResultsQuery) with the page cursors the site issues. Filters: posted_within_days, remote_only, easy_apply_only, sort, min_salary, min_rating, seniority, radius_miles, employer_size, employer_id, industry_id.

### When to use

Start here for job discovery and employer comparison by hiring activity. Resolve a city/state with suggest_locations first when you need a location; pass next_cursor back as cursor for the following page. Sponsored cards are mixed in and page composition varies between fetches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "data analyst"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page of the same search. Pass it with the same keyword, location and filters. |
| `easy_apply_only` | boolean | No | Only jobs that take Glassdoor's Easy Apply (applicationType=1). |
| `employer_id` | number | No | Only jobs from this Glassdoor employer id (companyId; id from suggest_employers, e.g. 9079 for Google). |
| `employer_size` | number | No | Employer size band (employerSizes): 1 = 1-50, 2 = 51-200, 3 = 201-500, 4 = 501-1000, 5 = 1001+ employees. |
| `industry_id` | number | No | Glassdoor industry id (industryNId) as listed in the site's industry filter. |
| `keyword` | string | Yes | Job title or keywords, e.g. "data analyst" or "registered nurse" (the site's sc.keyword). Must contain a letter or digit. |
| `location_id` | number | No | Glassdoor location id (location_id from suggest_locations, e.g. 1132348 for New York, NY; 428 for New York State; 1 for the United States). Omit to search the whole United States. |
| `location_type` | string | No | Kind of location_id as Glassdoor codes it (location_type from suggest_locations): C city, S state, N country. Default C. |
| `min_rating` | number | No | Minimum employer overall rating, 1 to 4 stars (minRating). |
| `min_salary` | number | No | Annual pay floor in USD (minSalary); the site's UI steps are 40000 to 180000 by 20000, other values are passed through as given. |
| `posted_within_days` | number | No | Only jobs posted within the last N days (the site's fromAge filter; its UI offers 1, 3, 7, 14 and 30). |
| `radius_miles` | number | No | Search radius around a city location in miles (radius). The site's default is 50 for a city; 0 means the exact location only. |
| `remote_only` | boolean | No | Only remote jobs (remoteWorkType=1). |
| `seniority` | string | No | Seniority level (seniorityType). |
| `sort` | string | No | Result order: the site's relevance (default), newest first (date_desc) or oldest first (date_asc). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters_applied": [],
  "jobs": [
    {
      "age_days": 1,
      "easy_apply": false,
      "employer": {
        "id": 42973,
        "name": "Arkansas Department of Correction",
        "rating": 3,
        "short_name": "Arkansas Department of Correction"
      },
      "listing_id": 1010351966861,
      "location": {
        "id": 5022124,
        "name": "Long Island-Queens",
        "type": "C"
      },
      "normalized_title": "data analyst",
      "pay": {
        "currency": "USD",
        "p10": 62868,
        "p50": 67583,
        "p90": 72298,
        "period": "ANNUAL",
        "source": "EMPLOYER_PROVIDED"
      },
      "snippet": "As a prospective employee of the City of New York, you may be eligible for federal loan forgiveness programs and state repayment assistance programs.",
      "sponsored": false,
      "title": "Data Analyst",
      "url": "https://www.glassdoor.com/job-listing/data-analyst-arkansas-department-of-correction-JV_IC5022124_KO0,12_KE13,46.htm?jl=1010351966861"
    }
  ],
  "next_cursor": "gd1|2||united-states-data-analyst-jobs|IL.0,13_KO14,26|AB4AAYEAHgAAAAAAAAAAAAAAAmkVDwcARAEBAQsChwWYDxGXf+Zx2jtIs5RGet2AhspFAKc/WRiNsVn6fMZ3fEiQw7YfJE17PLgNT4...",
  "observed_at_ms": 1797150587618,
  "page": 1,
  "query": {
    "keyword": "data analyst",
    "location": null
  },
  "related_job_titles": [
    "data specialist"
  ],
  "source_url": "https://www.glassdoor.com/Job/united-states-data-analyst-jobs-SRCH_IL.0,13_KO14,26.htm",
  "total_jobs": 14946
}
```

### Notes

- Data comes from Glassdoor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/search-jobs.json`](../../../catalog/models/glassdoor/search-jobs.json) · Store page: https://www.sandbase.ai/model/glassdoor/search-jobs
