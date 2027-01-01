# Rotten Tomatoes API: 5 endpoints with pricing and code examples

Call 5 Rotten Tomatoes endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rottentomatoes/browse`](../models/rottentomatoes/browse.md) | Use for what is playing, new on streaming, upcoming or top-rated by genre or service; pass next_cursor as cursor for more. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rottentomatoes%2Fbrowse#inspect) |
| [`rottentomatoes/reviews`](../models/rottentomatoes/reviews.md) | Use to see what critics and audiences said; for scores and counts use title. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rottentomatoes%2Freviews#inspect) |
| [`rottentomatoes/scores-bulk`](../models/rottentomatoes/scores-bulk.md) | Use for lists of titles, such as a filmography or a watchlist; pass URLs or paths from search or browse. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rottentomatoes%2Fscores-bulk#inspect) |
| [`rottentomatoes/search`](../models/rottentomatoes/search.md) | Use to find a title's path when you only have its name, or to compare scores of same-named titles; for full scores, consensus and details… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rottentomatoes%2Fsearch#inspect) |
| [`rottentomatoes/title`](../models/rottentomatoes/title.md) | Pass a rottentomatoes.com URL (url) or a site path from search or browse (path). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=rottentomatoes%2Ftitle#inspect) |

## Quick start

[Preview `rottentomatoes/browse` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rottentomatoes%2Fbrowse) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rottentomatoes/browse", "list": "movies_in_theaters"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
