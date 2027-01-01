# Coursera API: 4 endpoints with pricing and code examples

Call 4 Coursera endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`coursera/get-course`](../models/coursera/get-course.md) | Retrieving structured details for a known Coursera course URL or slug. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=coursera%2Fget-course#inspect) |
| [`coursera/get-partner`](../models/coursera/get-partner.md) | Looking up a Coursera partner institution's official description, website, and location. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=coursera%2Fget-partner#inspect) |
| [`coursera/get-specialization`](../models/coursera/get-specialization.md) | Inspecting a Coursera Specialization or Professional Certificate credential and its constituent course IDs. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=coursera%2Fget-specialization#inspect) |
| [`coursera/list-courses`](../models/coursera/list-courses.md) | Listing or paginating Coursera courses with institution metadata and subject classifications. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=coursera%2Flist-courses#inspect) |

## Quick start

[Preview `coursera/get-course` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=coursera%2Fget-course) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coursera/get-course", "course": "machine-learning"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
