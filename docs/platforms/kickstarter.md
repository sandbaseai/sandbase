# Kickstarter API: 6 endpoints with pricing and code examples

Call 6 Kickstarter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kickstarter/get-project`](../models/kickstarter/get-project.md) | Full detail, reward tiers and add-ons for a project found with search_projects or suggest_projects, or from a pasted… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kickstarter%2Fget-project#inspect) |
| [`kickstarter/get-project-stats`](../models/kickstarter/get-project-stats.md) | Refresh backers and pledged totals for a known project without re-reading the full page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kickstarter%2Fget-project-stats#inspect) |
| [`kickstarter/list-categories`](../models/kickstarter/list-categories.md) | Find category ids and tag slugs for search_projects. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kickstarter%2Flist-categories#inspect) |
| [`kickstarter/search-locations`](../models/kickstarter/search-locations.md) | Turn a city or region name into a `woe_id` before filtering search_projects by location. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kickstarter%2Fsearch-locations#inspect) |
| [`kickstarter/search-projects`](../models/kickstarter/search-projects.md) | Discover projects before fetching one with get_project. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kickstarter%2Fsearch-projects#inspect) |
| [`kickstarter/suggest-projects`](../models/kickstarter/suggest-projects.md) | Resolve a project name to its id, creator and slug quickly; prefer search_projects for filtered, paginated discovery. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kickstarter%2Fsuggest-projects#inspect) |

## Quick start

[Preview `kickstarter/get-project` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kickstarter%2Fget-project) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/get-project", "creator": "crowdgames", "slug": "543943974"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
