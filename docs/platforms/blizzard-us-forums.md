# Blizzard US Forums API: 7 endpoints with pricing and code examples

Call 7 Blizzard US Forums endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`us-forums-blizzard/get-post`](../models/us-forums-blizzard/get-post.md) | Fetch a single post found through search_posts, latest_posts or a user's activity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Fget-post#inspect) |
| [`us-forums-blizzard/get-topic`](../models/us-forums-blizzard/get-topic.md) | Read a discussion found through list_topics or search_posts; page through long threads with `page` (and a smaller `page_size` when only… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Fget-topic#inspect) |
| [`us-forums-blizzard/get-user`](../models/us-forums-blizzard/get-user.md) | Who is behind a post, and what else they wrote on this forum. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Fget-user#inspect) |
| [`us-forums-blizzard/latest-posts`](../models/us-forums-blizzard/latest-posts.md) | A firehose of what is being said right now on a forum (news-style monitoring); filter by category_id or topic on the caller's side. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Flatest-posts#inspect) |
| [`us-forums-blizzard/list-categories`](../models/us-forums-blizzard/list-categories.md) | Discovery: find the category ids to pass to list_topics (for example the WoW: Forever categories on en/wow) or to read a site's structure. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Flist-categories#inspect) |
| [`us-forums-blizzard/list-topics`](../models/us-forums-blizzard/list-topics.md) | List forum topics from Blizzard US discussion boards with excerpts, view counters, and links by filtering on site, category ID, locale,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Flist-topics#inspect) |
| [`us-forums-blizzard/search-posts`](../models/us-forums-blizzard/search-posts.md) | Search Blizzard US forums by query keywords with filters for site, category, and date range. Get matching posts, author details, and topic… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=us-forums-blizzard%2Fsearch-posts#inspect) |

## Quick start

[Preview `us-forums-blizzard/get-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=us-forums-blizzard%2Fget-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-forums-blizzard/get-post", "post_id": 31473183}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
