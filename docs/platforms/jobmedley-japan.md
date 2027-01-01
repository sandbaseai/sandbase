# JobMedley Japan API: 4 endpoints with pricing and code examples

Call 4 JobMedley Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`job-medley/get-facility`](../models/job-medley/get-facility.md) | Inspecting a hospital, clinic, pharmacy, or care facility's profile and all open roles it is currently recruiting for. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=job-medley%2Fget-facility#inspect) |
| [`job-medley/get-job`](../models/job-medley/get-job.md) | Reading complete compensation, schedule, requirements, facility link, and description for a specific JobMedley job posting. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=job-medley%2Fget-job#inspect) |
| [`job-medley/list-occupations`](../models/job-medley/list-occupations.md) | List JobMedley healthcare and welfare occupations, slugs, and current job counts. Filter roles by Japanese keyword query and limit results. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=job-medley%2Flist-occupations#inspect) |
| [`job-medley/search-jobs`](../models/job-medley/search-jobs.md) | Finding open healthcare or medical job postings in Japan by occupation, prefecture, or keyword, returning job IDs, titles, salaries,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=job-medley%2Fsearch-jobs#inspect) |

## Quick start

[Preview `job-medley/get-facility` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=job-medley%2Fget-facility) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "job-medley/get-facility", "facility_id": "282619"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
