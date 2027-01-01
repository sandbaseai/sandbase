# n8n API: 6 endpoints with pricing and code examples

Call 6 n8n endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`community-n8n/get-topic`](../models/community-n8n/get-topic.md) | Read a job thread found by list_topics or search: the full posting text and the replies. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=community-n8n%2Fget-topic#inspect) |
| [`community-n8n/list-categories`](../models/community-n8n/list-categories.md) | List top-level categories from the n8n community forum, including IDs, descriptions, topic counts, and activity metrics with no required… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=community-n8n%2Flist-categories#inspect) |
| [`community-n8n/list-tags`](../models/community-n8n/list-tags.md) | List forum tags and topic counts from the n8n community forum. Filter tags by name substring, minimum topic count, and limit parameters. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=community-n8n%2Flist-tags#inspect) |
| [`community-n8n/list-topics`](../models/community-n8n/list-topics.md) | Recent job threads: category `jobs` with order `created` and title_contains `[hiring]`; any category's newest or most active threads;… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=community-n8n%2Flist-topics#inspect) |
| [`community-n8n/recent-posts`](../models/community-n8n/recent-posts.md) | A cheap change feed: what was posted in the last minutes/hours anywhere on the forum. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=community-n8n%2Frecent-posts#inspect) |
| [`community-n8n/search`](../models/community-n8n/search.md) | Keyword search such as `[HIRING]` limited to the jobs category, or any query a forum visitor would type into the search box. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=community-n8n%2Fsearch#inspect) |

## Quick start

[Preview `community-n8n/get-topic` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=community-n8n%2Fget-topic) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "community-n8n/get-topic", "topic_id": 7}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
