# ZipRecruiter API: 6 endpoints with pricing and code examples

Call 6 ZipRecruiter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ziprecruiter/company-jobs`](../models/ziprecruiter/company-jobs.md) | Find open positions and total listing counts for a specified employer by company slug, target US city and state, and optional search radius. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fcompany-jobs#inspect) |
| [`ziprecruiter/job`](../models/ziprecruiter/job.md) | After search_jobs or company_jobs, with a card's url. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fjob#inspect) |
| [`ziprecruiter/salary`](../models/ziprecruiter/salary.md) | salary benchmark for a title and city; not a posting's salary (that is on the job card). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fsalary#inspect) |
| [`ziprecruiter/search-jobs`](../models/ziprecruiter/search-jobs.md) | Start here to find job detail URLs and company slugs; pass page=next_page to continue. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fsearch-jobs#inspect) |
| [`ziprecruiter/suggest-locations`](../models/ziprecruiter/suggest-locations.md) | Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fsuggest-locations#inspect) |
| [`ziprecruiter/suggest-titles`](../models/ziprecruiter/suggest-titles.md) | Normalize free text into a title ZipRecruiter knows before search_jobs or salary. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ziprecruiter%2Fsuggest-titles#inspect) |

## Quick start

[Preview `ziprecruiter/company-jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ziprecruiter%2Fcompany-jobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/company-jobs", "company_slug": "Walmart", "location": "Austin, TX"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
