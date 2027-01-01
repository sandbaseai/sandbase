# Substack API: 7 endpoints with pricing and code examples

Call 7 Substack endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`substack/comments`](../models/substack/comments.md) | List comments, replies, like counts, and commenter profiles from a specific Substack post URL. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=substack%2Fcomments#inspect) |
| [`substack/notes`](../models/substack/notes.md) | List short-form notes and restacks for a specific Substack creator using their username or profile URL. | [$0.002084–$0.016672 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=substack%2Fnotes#inspect) |
| [`substack/post-search`](../models/substack/post-search.md) | Search public Substack posts across all publications by keyword. Returns matching articles with engagement metrics, excerpts, author… | [$0.002876 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=substack%2Fpost-search#inspect) |
| [`substack/posts`](../models/substack/posts.md) | Pull posts from any Substack publication by its URL, or pass a single post URL (…/p/slug) to fetch just that one article. Returns title,… | [variable (reference: $0.0444)](https://sandbaseai.github.io/cli/?model=substack%2Fposts#inspect) |
| [`substack/profile`](../models/substack/profile.md) | Look up account metadata, follower counts, and associated newsletters for any Substack author using their handle or profile URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=substack%2Fprofile#inspect) |
| [`substack/publication`](../models/substack/publication.md) | Look up profile metadata and author information for a Substack newsletter using its URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=substack%2Fpublication#inspect) |
| [`substack/search`](../models/substack/search.md) | Search Substack newsletters and creator profiles using a keyword query. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=substack%2Fsearch#inspect) |

## Quick start

[Preview `substack/comments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=substack%2Fcomments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/comments", "url": "https://astralcodexten.substack.com/p/highlights-from-the-comments-on-the-491"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
