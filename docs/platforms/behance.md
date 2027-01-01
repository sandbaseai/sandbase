# Behance API: 2 endpoints with pricing and code examples

Call 2 Behance endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`behance/profile`](../models/behance/profile.md) | Look up Behance user profile information using an account handle. Returns public account metadata and profile attributes for the matching… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=behance%2Fprofile#inspect) |
| [`behance/search`](../models/behance/search.md) | Search for Behance users and artist profiles using keywords matching names or design specialties. Returns profile summaries with follower… | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=behance%2Fsearch#inspect) |

## Quick start

[Preview `behance/profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=behance%2Fprofile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "behance/profile", "username": "adobe"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
