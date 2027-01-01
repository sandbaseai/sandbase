# Patreon API: 4 endpoints with pricing and code examples

Call 4 Patreon endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`patreon/explore`](../models/patreon/explore.md) | List ranked creators within a specific Patreon directory category. Requires a category identifier such as podcasts or top-1000. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=patreon%2Fexplore#inspect) |
| [`patreon/profile`](../models/patreon/profile.md) | Look up public Patreon creator profile details using a creator handle, username slug, or profile URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=patreon%2Fprofile#inspect) |
| [`patreon/search`](../models/patreon/search.md) | Search for Patreon profiles by keyword to retrieve public account metadata, patron totals, and post counts. | [$0.036–$0.108 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=patreon%2Fsearch#inspect) |
| [`patreon/user-posts`](../models/patreon/user-posts.md) | List public posts and engagement statistics for a Patreon creator using their profile handle or vanity URL. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=patreon%2Fuser-posts#inspect) |

## Quick start

[Preview `patreon/explore` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=patreon%2Fexplore) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "patreon/explore", "category": "podcasts"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
