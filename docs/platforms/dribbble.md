# Dribbble API: 8 endpoints with pricing and code examples

Call 8 Dribbble endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dribbble/jobs`](../models/dribbble/jobs.md) | List currently open design jobs on Dribbble with optional filtering by title, company, or location. | [$0.088355 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dribbble%2Fjobs#inspect) |
| [`dribbble/profile`](../models/dribbble/profile.md) | Fetch public account details, professional status, and listed skills for a specific Dribbble user handle. | [$0.005396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dribbble%2Fprofile#inspect) |
| [`dribbble/search`](../models/dribbble/search.md) | Search Dribbble for designers and creative agencies using keywords, locations, categories, and budget criteria. | [$0.002084–$0.008336 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=dribbble%2Fsearch#inspect) |
| [`dribbble/services`](../models/dribbble/services.md) | List design and development services available on Dribbble with optional category filtering. | [$0.032688 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dribbble%2Fservices#inspect) |
| [`dribbble/shots`](../models/dribbble/shots.md) | Search design shots on Dribbble using keywords to retrieve project previews, designer information, and engagement metrics. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=dribbble%2Fshots#inspect) |
| [`dribbble/showcase`](../models/dribbble/showcase.md) | List featured design shots from the Dribbble designer directory, optionally filtered by designer location. | [$0.162 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dribbble%2Fshowcase#inspect) |
| [`dribbble/user-services`](../models/dribbble/user-services.md) | List all services offered by a specific Dribbble designer, including pricing text, turnaround times, and preview assets. Takes a designer… | [$0.008166 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dribbble%2Fuser-services#inspect) |
| [`dribbble/user-shots`](../models/dribbble/user-shots.md) | Get recent shots from a Dribbble designer profile using their username or profile link. | [$0.028791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=dribbble%2Fuser-shots#inspect) |

## Quick start

[Preview `dribbble/jobs` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dribbble%2Fjobs) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/jobs"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
