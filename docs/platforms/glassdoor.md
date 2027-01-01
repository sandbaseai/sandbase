# Glassdoor API: 10 endpoints with pricing and code examples

Call 10 Glassdoor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`glassdoor/companies`](../models/glassdoor/companies.md) | Search companies on Glassdoor by name and get company ID, rating, review and salary counts, size, industry and headquarters. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=glassdoor%2Fcompanies#inspect) |
| [`glassdoor/interviews`](../models/glassdoor/interviews.md) | List candidate interview experiences, questions, and hiring outcomes for an employer using a Glassdoor company URL. Filter interview… | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=glassdoor%2Finterviews#inspect) |
| [`glassdoor/jobs`](../models/glassdoor/jobs.md) | Search Glassdoor job listings by keyword and location, with title, company, rating, salary estimate, location and posting age. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=glassdoor%2Fjobs#inspect) |
| [`glassdoor/profile`](../models/glassdoor/profile.md) | Look up company profiles, industry categories, competitor lists, and platform section links using a Glassdoor company overview or reviews… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=glassdoor%2Fprofile#inspect) |
| [`glassdoor/reviews`](../models/glassdoor/reviews.md) | Get employee reviews for a company on Glassdoor by company ID, with rating, pros, cons, job title, date and sub-ratings. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=glassdoor%2Freviews#inspect) |
| [`glassdoor/salaries`](../models/glassdoor/salaries.md) | List role-based compensation statistics and salary ranges for an organization using its Glassdoor profile URL. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=glassdoor%2Fsalaries#inspect) |
| [`glassdoor/search-jobs`](../models/glassdoor/search-jobs.md) | Start here for job discovery and employer comparison by hiring activity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassdoor%2Fsearch-jobs#inspect) |
| [`glassdoor/suggest-employers`](../models/glassdoor/suggest-employers.md) | Find Glassdoor employers matching a search term. Get autocomplete suggestions including company names, employer IDs, website domains, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassdoor%2Fsuggest-employers#inspect) |
| [`glassdoor/suggest-keywords`](../models/glassdoor/suggest-keywords.md) | Normalize a free-text role to the job titles Glassdoor knows before search_jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassdoor%2Fsuggest-keywords#inspect) |
| [`glassdoor/suggest-locations`](../models/glassdoor/suggest-locations.md) | Resolve a place name to a Glassdoor location id before search_jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=glassdoor%2Fsuggest-locations#inspect) |

## Quick start

[Preview `glassdoor/companies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=glassdoor%2Fcompanies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/companies", "q": "nvidia"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
