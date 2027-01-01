# JobLeads API: 2 endpoints with pricing and code examples

Call 2 JobLeads endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jobleads/get-job`](../models/jobleads/get-job.md) | Given a jobleads.com job URL such as https://www.jobleads.com/us/job/{title}--{city}--{id}, or a URL from search_jobs, to read the full… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobleads%2Fget-job#inspect) |
| [`jobleads/search-jobs`](../models/jobleads/search-jobs.md) | Search JobLeads for job listings by keyword, location, and country code. Get up to 10 results with job IDs, titles, locations, and salary… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobleads%2Fsearch-jobs#inspect) |

## Quick start

[Preview `jobleads/get-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jobleads%2Fget-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jobleads/get-job", "url": "https://www.jobleads.com/us/job/onsite-staffing-coordinator-workforce-attendance-lead--hanover--eb87518da5e1634ee6ce1d0b1bedcaa66"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
