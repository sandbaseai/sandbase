# BBB API: 4 endpoints with pricing and code examples

Call 4 BBB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bbb/complaints`](../models/bbb/complaints.md) | One page (10) of the public complaint history for a BBB business identified by profile URL or bbb_id + business_id: complaint type,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bbb%2Fcomplaints#inspect) |
| [`bbb/profile`](../models/bbb/profile.md) | One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bbb%2Fprofile#inspect) |
| [`bbb/reviews`](../models/bbb/reviews.md) | One page (10) of BBB customer reviews for a business identified by profile URL or bbb_id + business_id: star rating, reviewer display… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bbb%2Freviews#inspect) |
| [`bbb/search`](../models/bbb/search.md) | Find BBB business profiles by business name or category near a place (US or Canada). | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bbb%2Fsearch#inspect) |

## Quick start

[Preview `bbb/complaints` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bbb%2Fcomplaints) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/complaints", "bbb_id": "0825", "business_id": "90019908"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
