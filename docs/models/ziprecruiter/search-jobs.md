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
  -d '{"model": "ziprecruiter/search-jobs", "title": "Video Recorder - Remote"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/search-jobs', {'title': 'Video Recorder - Remote'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/search-jobs", {
  "title": "Video Recorder - Remote"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/search-jobs", sandbase.Params{
	"title": "Video Recorder - Remote",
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

Search ZipRecruiter US jobs by title, optionally in a city ("Austin, TX"), one page of 20 job cards: listing key, jid, title, company, location, salary range (min/max, interval, annualized), employment and location types, benefits, posting/change times, snippet and the job detail URL. Without filters the cards come from the public /Jobs/<Title>/-in-<City>,<ST>[/<page>] directory page; with posted_within_days and/or min_annual_pay they come from the site's interactive search (/jobs-search?days=&refine_by_salary=) with those filters applied server-side. Sponsored placements are mixed in and page composition can vary between fetches.

### When to use

Start here to find job detail URLs and company slugs; pass page=next_page to continue. Filter by posting date (posted_within_days) and annual salary floor (min_annual_pay); title and city/state select the page. Distance, employment-type and location-type filters are not exposed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title": "Video Recorder - Remote"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "jobs": [
    {
      "benefits": [],
      "company": {
        "hiring_company_id": "5d34adfe",
        "name": "YO AI Labs",
        "uuid": "uYYdRDSTxdPeVltN904h8nYLw/o="
      },
      "company_url": "https://www.ziprecruiter.com/co/YO-AI-Labs/Jobs",
      "employment_types": [
        "full_time"
      ],
      "is_new": true,
      "jid": "0c13727504b8adf8",
      "listing_key": "OuyXsZPwT-kwogSAbq7rVA",
      "location": {
        "city": "Austin",
        "country_code": "US",
        "display_name": "Austin, TX US",
        "state_code": "TX"
      },
      "location_types": [
        "remote"
      ],
      "pay": {
        "currency": "USD",
        "interval": "hour",
        "max": 100,
        "max_annual": 200000,
        "min": 50,
        "min_annual": 100000,
        "source": "provided",
        "text": "$50 - $100/hr"
      },
      "posted_at_utc": "2026-09-19T21:27:19Z",
      "short_description": "Full-Stack Software Engineer Location: Global, Fully Remote Job Type: Contractor | ~15 hours/week Schedule: Flexible We're looking for experienced Full-Stack...",
      "title": "Sr. Full-Stack Software Engineer - Remote",
      "updated_at": "2026-09-19T21:29:34.105947855Z",
      "url": "https://www.ziprecruiter.com/c/YO-AI-Labs/Job/Sr.-Full-Stack-Software-Engineer-Remote/-in-Austin,TX?jid=0c13727504b8adf8"
    }
  ],
  "next_page": 2,
  "observed_at_ms": 1789907482389,
  "page": 1,
  "query": {
    "country": "US",
    "location": "Austin, TX",
    "title": "Software Engineer"
  },
  "source_url": "https://www.ziprecruiter.com/Jobs/Software-Engineer/-in-Austin,TX",
  "total_listings": 472
}
```

### Notes

- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/search-jobs.json`](../../../catalog/models/ziprecruiter/search-jobs.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/search-jobs
