# Wowhead API: 13 endpoints with pricing and code examples

Call 13 Wowhead endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`wowhead/blue-tracker`](../models/wowhead/blue-tracker.md) | Official Blizzard community communication (hotfixes, dev notes, forum replies). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fblue-tracker#inspect) |
| [`wowhead/blue-tracker-news`](../models/wowhead/blue-tracker-news.md) | Read a Blizzard news article mirrored by Wowhead Blue Tracker. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fblue-tracker-news#inspect) |
| [`wowhead/blue-tracker-topic`](../models/wowhead/blue-tracker-topic.md) | Read the full Blizzard replies of a topic listed by `blue_tracker` (kind `topic`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fblue-tracker-topic#inspect) |
| [`wowhead/comment-replies`](../models/wowhead/comment-replies.md) | Retrieve the complete public reply array for a comment from comments_list, including replies omitted from the page preview. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fcomment-replies#inspect) |
| [`wowhead/comments-list`](../models/wowhead/comments-list.md) | Read public comments from a Wowhead guide, news article or database page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fcomments-list#inspect) |
| [`wowhead/forum-topic`](../models/wowhead/forum-topic.md) | Read a thread found through forum_topics, a pasted topic URL or a last_post link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fforum-topic#inspect) |
| [`wowhead/forum-topics`](../models/wowhead/forum-topics.md) | Browse or collect community discussion on a board, then read threads with forum_topic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fforum-topics#inspect) |
| [`wowhead/guide-get`](../models/wowhead/guide-get.md) | Read a public Wowhead guide (class, build, leveling or any other category) with its complete authored body markup, author,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fguide-get#inspect) |
| [`wowhead/guides-search`](../models/wowhead/guides-search.md) | Discover public WoW guides by branch, category, title query, class and specialization. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fguides-search#inspect) |
| [`wowhead/news-article`](../models/wowhead/news-article.md) | Read a news post found through `news_feed`, `news_list` or `search_suggest` (type 162) in full. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fnews-article#inspect) |
| [`wowhead/news-feed`](../models/wowhead/news-feed.md) | The quickest way to get recent Wowhead news for a game branch with exact timestamps and source links (for example WoW Forever news). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fnews-feed#inspect) |
| [`wowhead/news-list`](../models/wowhead/news-list.md) | Browse or page through Wowhead news beyond the RSS window, or filter by news type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Fnews-list#inspect) |
| [`wowhead/tooltip`](../models/wowhead/tooltip.md) | Look up a game entity's name and tooltip by id (ids come from `search_suggest`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wowhead%2Ftooltip#inspect) |

## Quick start

[Preview `wowhead/blue-tracker` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wowhead%2Fblue-tracker) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wowhead/blue-tracker"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
