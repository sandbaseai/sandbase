# Hirebase API: 9 endpoints with pricing and code examples

Call 9 Hirebase endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hirebase/companies-get`](../models/hirebase/companies-get.md) | One company's profile from its Hirebase slug: size, industries, headquarters, funding, culture and services. | [variable (reference: $0.008)](https://sandbaseai.github.io/cli/?model=hirebase%2Fcompanies-get#inspect) |
| [`hirebase/companies-jobs`](../models/hirebase/companies-jobs.md) | List one company's open jobs from its Hirebase slug, optionally by category or source board. | [variable (reference: $0.4)](https://sandbaseai.github.io/cli/?model=hirebase%2Fcompanies-jobs#inspect) |
| [`hirebase/companies-search`](../models/hirebase/companies-search.md) | Find companies by name, website, LinkedIn page, description, industry, headquarters, funding or technology, and get their Hirebase slug. | [variable (reference: $0.2)](https://sandbaseai.github.io/cli/?model=hirebase%2Fcompanies-search#inspect) |
| [`hirebase/insights-company`](../models/hirebase/insights-company.md) | One company's hiring aggregates: salary percentiles, remote share, top roles and technologies across its jobs. | [variable (reference: $0.168)](https://sandbaseai.github.io/cli/?model=hirebase%2Finsights-company#inspect) |
| [`hirebase/insights-market`](../models/hirebase/insights-market.md) | Aggregate a job market in one call: which companies hire most, salary percentiles, remote share and top technologies for jobs matching the… | [variable (reference: $0.168)](https://sandbaseai.github.io/cli/?model=hirebase%2Finsights-market#inspect) |
| [`hirebase/insights-salary-benchmark`](../models/hirebase/insights-salary-benchmark.md) | Benchmark a role's posted salary against comparable postings: percentiles, sample size, trend and where a proposed range sits. | [variable (reference: $0.336)](https://sandbaseai.github.io/cli/?model=hirebase%2Finsights-salary-benchmark#inspect) |
| [`hirebase/jobs-lookup`](../models/hirebase/jobs-lookup.md) | Get the Hirebase records for job posting URLs you already have. | [variable (reference: $0.4)](https://sandbaseai.github.io/cli/?model=hirebase%2Fjobs-lookup#inspect) |
| [`hirebase/jobs-neural-search`](../models/hirebase/jobs-neural-search.md) | Find jobs by meaning from a free-text description, from jobs you already have, or from a resume, optionally with hard filters. | [variable (reference: $0.08)](https://sandbaseai.github.io/cli/?model=hirebase%2Fjobs-neural-search#inspect) |
| [`hirebase/jobs-search`](../models/hirebase/jobs-search.md) | Use to see which companies are hiring for a role right now, a hiring signal for sales prospecting and recruiting: each job carries the… | [variable (reference: $0.4)](https://sandbaseai.github.io/cli/?model=hirebase%2Fjobs-search#inspect) |

## Quick start

[Preview `hirebase/companies-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hirebase%2Fcompanies-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hirebase/companies-get", "company_slug": "google"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
