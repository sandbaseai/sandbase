# ZipRecruiter Search Jobs API: pricing, parameters and code examples

`ziprecruiter/search-jobs` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find job detail URLs and company slugs; pass page=next_page to continue.

## Pricing

- **$0.01 per call** (USD)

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

This API searches ZipRecruiter US job postings by title and optional city or state, returning batches of 20 job cards containing titles, companies, locations, salary ranges, and job URLs. Requests require a job title string and can be refined using location, page numbers, or recency filters. It allows you to paginate through public directory listings or interactive search results.

### Use cases

- Find active job postings and URLs matching a specific job title in a target US metropolitan area.
- Monitor newly published job listings by filtering for postings created within the last 1 to 30 days.
- Collect initial job IDs and detail links to subsequently query detailed listings via [ziprecruiter/job](/apis/ziprecruiter/job).
- Discover companies actively hiring for specific roles in order to explore their full openings via [ziprecruiter/company-jobs](/apis/ziprecruiter/company-jobs).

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b0a25d5a5766bda351af8634cd8e3d7171fb636b403a06668319c706e75f7d81",
      "capability": "jobs/search_jobs",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "anubDVVtcpN",
      "feedbackToken": "v1.WyJiMGEyNWQ1YTU3NjZiZGEzNTFhZjg2MzRjZDhlM2Q3MTcxZmI2MzZiNDAzYTA2NjY4MzE5YzcwNmU3NWY3ZDgxIiwiemlwcmVjcnVpdGVyLWNvbSIsImpvYnMvc2VhcmNoX2pvYnMiLDE3OTcxNjgyMz...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "ziprecruiter-com",
      "providerRequestId": "cb3efdc2-571c-4098-85fb-032ef5898eca",
      "workflowRunId": "cb3efdc2-571c-4098-85fb-032ef5898eca"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of execution results and status reports for the attempted search operations. |
| `alexandria[].alexandriaId` | A unique hex-encoded string identifying the execution attempt. |
| `alexandria[].capability` | The specific internal search operation executed, such as 'jobs/search_jobs'. |
| `alexandria[].error.code` | The machine-readable error string, such as 'not_found', returned when no listings match the query. |
| `alexandria[].error.message` | A human-readable explanation of why the search returned no results or failed. |
| `alexandria[].error.status` | The HTTP-style status code representing the outcome of the request, such as 404. |
| `alexandria[].provider` | The identifier of the underlying target platform, such as 'ziprecruiter-com'. |
| `alexandria[].workflowRunId` | The UUID tracking the backend workflow run for the query. |

### Notes

- Location must be formatted as a US city and two-letter state code, such as 'Austin, TX'; leaving it empty searches national postings.
- Pagination is 1-based with 20 job cards per page, navigated by incrementing the 'page' parameter with next_page values.
- Applying 'posted_within_days' (typically 1, 5, 10, or 30) or 'min_annual_pay' switches the data retrieval from public directory listings to the interactive search endpoint.
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/search-jobs.json`](../../../catalog/models/ziprecruiter/search-jobs.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/search-jobs
