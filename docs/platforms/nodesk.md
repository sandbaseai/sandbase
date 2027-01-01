# NoDesk API: 4 endpoints with pricing and code examples

Call 4 NoDesk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nodesk/get-company`](../models/nodesk/get-company.md) | Company details and its open roles after search_jobs or get_job returned a company slug, or for a pasted… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nodesk%2Fget-company#inspect) |
| [`nodesk/get-job`](../models/nodesk/get-job.md) | Get the full posting and the official apply link for a job found through search_jobs, latest_jobs, get_company or a pasted… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nodesk%2Fget-job#inspect) |
| [`nodesk/latest-jobs`](../models/nodesk/latest-jobs.md) | Monitor new postings or seed a crawl without a keyword; use search_jobs for filtering beyond the newest ten. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nodesk%2Flatest-jobs#inspect) |
| [`nodesk/search-jobs`](../models/nodesk/search-jobs.md) | Discover current remote jobs by keyword, role, tag or applicant region; the returned slug feeds get_job and the company slug feeds… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nodesk%2Fsearch-jobs#inspect) |

## Quick start

[Preview `nodesk/get-company` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nodesk%2Fget-company) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodesk/get-company", "slug": "crowdstrike"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
