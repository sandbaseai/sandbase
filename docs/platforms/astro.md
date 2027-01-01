# Astro API: 4 endpoints with pricing and code examples

Call 4 Astro endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`astro-build/get-theme`](../models/astro-build/get-theme.md) | Inspecting a specific Astro theme's title, description, repository URL, and live demo link. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=astro-build%2Fget-theme#inspect) |
| [`astro-build/list-blog-posts`](../models/astro-build/list-blog-posts.md) | Tracking Astro framework releases, changelogs, and official announcements. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=astro-build%2Flist-blog-posts#inspect) |
| [`astro-build/search-integrations`](../models/astro-build/search-integrations.md) | Finding official and community Astro integrations, adapters, UI frameworks, and plugins with weekly download counts. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=astro-build%2Fsearch-integrations#inspect) |
| [`astro-build/search-themes`](../models/astro-build/search-themes.md) | Discovering Astro starter templates and themes filtered by topic or pricing. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=astro-build%2Fsearch-themes#inspect) |

## Quick start

[Preview `astro-build/get-theme` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=astro-build%2Fget-theme) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "astro-build/get-theme", "slug": "starlight"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
