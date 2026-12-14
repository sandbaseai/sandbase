# BBB API: 4 endpoints with pricing and code examples

Call 4 BBB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`bbb/complaints`](../models/bbb/complaints.md) | One page (10) of the public complaint history for a BBB business identified by profile URL or bbb_id + business_id: complaint type,… | about $0.002 per call |
| [`bbb/profile`](../models/bbb/profile.md) | One BBB business profile identified by its bbb.org profile URL or by bbb_id + business_id (from search): BBB letter grade with reasons,… | about $0.002 per call |
| [`bbb/reviews`](../models/bbb/reviews.md) | One page (10) of BBB customer reviews for a business identified by profile URL or bbb_id + business_id: star rating, reviewer display… | about $0.002 per call |
| [`bbb/search`](../models/bbb/search.md) | Find BBB business profiles by business name or category near a place (US or Canada). | about $0.002 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/complaints"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
