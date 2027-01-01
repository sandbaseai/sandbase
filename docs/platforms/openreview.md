# OpenReview API: 4 endpoints with pricing and code examples

Call 4 OpenReview endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openreview/get-venue`](../models/openreview/get-venue.md) | Resolve a venue id from list_venues or a `venue_id` from search results into its name, dates and public-submission policy, or check which… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openreview%2Fget-venue#inspect) |
| [`openreview/list-venues`](../models/openreview/list-venues.md) | List OpenReview venue IDs and URLs across the catalog. Filter conferences and journals by substring queries, scope selectors, limits, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openreview%2Flist-venues#inspect) |
| [`openreview/search-replies`](../models/openreview/search-replies.md) | Find public reviews or discussion that mention a topic, or read how a venue's reviewers rated papers on a subject. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openreview%2Fsearch-replies#inspect) |
| [`openreview/search-submissions`](../models/openreview/search-submissions.md) | Find papers by topic, title, author or keyword, or find the forum id and venue id behind a paper. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openreview%2Fsearch-submissions#inspect) |

## Quick start

[Preview `openreview/get-venue` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openreview%2Fget-venue) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openreview/get-venue", "venue_id": "TMLR"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
