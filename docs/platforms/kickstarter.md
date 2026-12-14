# Kickstarter API: 6 endpoints with pricing and code examples

Call 6 Kickstarter endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`kickstarter/get-project`](../models/kickstarter/get-project.md) | Full detail, reward tiers and add-ons for a project found with search_projects or suggest_projects, or from a pasted… | about $0.01 per call |
| [`kickstarter/get-project-stats`](../models/kickstarter/get-project-stats.md) | Refresh backers and pledged totals for a known project without re-reading the full page. | about $0.01 per call |
| [`kickstarter/list-categories`](../models/kickstarter/list-categories.md) | Find category ids and tag slugs for search_projects. | about $0.01 per call |
| [`kickstarter/search-locations`](../models/kickstarter/search-locations.md) | Turn a city or region name into a `woe_id` before filtering search_projects by location. | about $0.01 per call |
| [`kickstarter/search-projects`](../models/kickstarter/search-projects.md) | Discover projects before fetching one with get_project. | about $0.01 per call |
| [`kickstarter/suggest-projects`](../models/kickstarter/suggest-projects.md) | Resolve a project name to its id, creator and slug quickly; prefer search_projects for filtered, paginated discovery. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/get-project"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
