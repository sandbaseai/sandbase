# Spreaker API: 9 endpoints with pricing and code examples

Call 9 Spreaker endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`spreaker/get-episode`](../models/spreaker/get-episode.md) | You have an episode_id or a spreaker.com/episode/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Fget-episode#inspect) |
| [`spreaker/get-organization`](../models/spreaker/get-organization.md) | You have an organization_id or a spreaker.com/organization/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Fget-organization#inspect) |
| [`spreaker/get-show`](../models/spreaker/get-show.md) | You have a show_id or a spreaker.com/podcast/ URL and need the show's metadata. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Fget-show#inspect) |
| [`spreaker/get-user`](../models/spreaker/get-user.md) | You have a user_id (author_id on shows/episodes) or a spreaker.com/user/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Fget-user#inspect) |
| [`spreaker/list-category-shows`](../models/spreaker/list-category-shows.md) | Browse podcasts by topic; category permalinks and ids come back on get_show and list_user_shows results. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Flist-category-shows#inspect) |
| [`spreaker/list-organization-shows`](../models/spreaker/list-organization-shows.md) | Enumerate a network's podcasts after get_organization. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Flist-organization-shows#inspect) |
| [`spreaker/list-show-episodes`](../models/spreaker/list-show-episodes.md) | Enumerate a show's episodes after get_show or search_shows. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Flist-show-episodes#inspect) |
| [`spreaker/list-user-episodes`](../models/spreaker/list-user-episodes.md) | Follow everything one publisher releases regardless of show. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Flist-user-episodes#inspect) |
| [`spreaker/list-user-shows`](../models/spreaker/list-user-shows.md) | Enumerate a network's or author's podcasts after get_user. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spreaker%2Flist-user-shows#inspect) |

## Quick start

[Preview `spreaker/get-episode` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=spreaker%2Fget-episode) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spreaker/get-episode", "episode_id": 49908357}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
