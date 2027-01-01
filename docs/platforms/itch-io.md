# itch.io API: 6 endpoints with pricing and code examples

Call 6 itch.io endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`itch/autocomplete`](../models/itch/autocomplete.md) | Resolve a partial name to project ids and canonical URLs cheaply before calling get_project. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=itch%2Fautocomplete#inspect) |
| [`itch/browse-projects`](../models/itch/browse-projects.md) | Start here to find projects by category filters (for example free game assets tagged furniture). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=itch%2Fbrowse-projects#inspect) |
| [`itch/get-project`](../models/itch/get-project.md) | After browse_projects, search_projects or autocomplete returned a project URL, or when the caller pastes one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=itch%2Fget-project#inspect) |
| [`itch/list-creator-projects`](../models/itch/list-creator-projects.md) | List all games, assets, and projects published by a specific itch.io creator with pricing, active sales, and metadata using their profile… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=itch%2Flist-creator-projects#inspect) |
| [`itch/list-tags`](../models/itch/list-tags.md) | Find the exact tag slug to pass to browse_projects. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=itch%2Flist-tags#inspect) |
| [`itch/search-projects`](../models/itch/search-projects.md) | Find projects by name or keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=itch%2Fsearch-projects#inspect) |

## Quick start

[Preview `itch/autocomplete` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=itch%2Fautocomplete) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "itch/autocomplete", "query": "furniture"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
