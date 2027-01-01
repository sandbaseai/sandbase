# Fraunhofer jobs API: 5 endpoints with pricing and code examples

Call 5 Fraunhofer jobs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jobs-fraunhofer-de/get-job`](../models/jobs-fraunhofer-de/get-job.md) | After search_jobs or list_jobs_by_location, to read the full posting. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobs-fraunhofer-de%2Fget-job#inspect) |
| [`jobs-fraunhofer-de/list-facets`](../models/jobs-fraunhofer-de/list-facets.md) | To discover valid institute, state and entry-level filter values (and how many postings each has) before search_jobs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobs-fraunhofer-de%2Flist-facets#inspect) |
| [`jobs-fraunhofer-de/list-jobs-by-location`](../models/jobs-fraunhofer-de/list-jobs-by-location.md) | For every posting at a place with its date and institute; pass job_id to get_job for the full text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobs-fraunhofer-de%2Flist-jobs-by-location#inspect) |
| [`jobs-fraunhofer-de/list-locations`](../models/jobs-fraunhofer-de/list-locations.md) | To see where Fraunhofer is hiring, or to get cluster coordinates for list_jobs_by_location. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobs-fraunhofer-de%2Flist-locations#inspect) |
| [`jobs-fraunhofer-de/search-jobs`](../models/jobs-fraunhofer-de/search-jobs.md) | Start here for a keyword or filtered search; pass a row's job_id or url to get_job. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jobs-fraunhofer-de%2Fsearch-jobs#inspect) |

## Quick start

[Preview `jobs-fraunhofer-de/get-job` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jobs-fraunhofer-de%2Fget-job) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jobs-fraunhofer-de/get-job", "job_id": "1443637233"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
