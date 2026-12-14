# ZipRecruiter API: 6 endpoints with pricing and code examples

Call 6 ZipRecruiter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ziprecruiter/company-jobs`](../models/ziprecruiter/company-jobs.md) | After search_jobs, with the company slug from a card's company_url (e.g. | about $0.01 per call |
| [`ziprecruiter/job`](../models/ziprecruiter/job.md) | After search_jobs or company_jobs, with a card's url. | about $0.01 per call |
| [`ziprecruiter/salary`](../models/ziprecruiter/salary.md) | salary benchmark for a title and city; not a posting's salary (that is on the job card). | about $0.01 per call |
| [`ziprecruiter/search-jobs`](../models/ziprecruiter/search-jobs.md) | Start here to find job detail URLs and company slugs; pass page=next_page to continue. | about $0.01 per call |
| [`ziprecruiter/suggest-locations`](../models/ziprecruiter/suggest-locations.md) | Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take. | about $0.01 per call |
| [`ziprecruiter/suggest-titles`](../models/ziprecruiter/suggest-titles.md) | Normalize free text into a title ZipRecruiter knows before search_jobs or salary. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/company-jobs", "company_slug": "YO-AI-Labs", "location": "Austin, TX"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
