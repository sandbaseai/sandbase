# WordPress.org API: 5 endpoints with pricing and code examples

Call 5 WordPress.org endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`wordpress/get-core-releases`](../models/wordpress/get-core-releases.md) | Checking the latest stable WordPress Core version, security branches, download ZIP URLs, and runtime PHP/MySQL requirements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wordpress%2Fget-core-releases#inspect) |
| [`wordpress/get-plugin`](../models/wordpress/get-plugin.md) | Checking version, active installs, WordPress/PHP compatibility, support resolution metrics, tags, and download link for a specific plugin. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wordpress%2Fget-plugin#inspect) |
| [`wordpress/get-theme`](../models/wordpress/get-theme.md) | Inspecting a WordPress theme's version, author, downloads, rating, preview URL, tags, and PHP/WP requirements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wordpress%2Fget-theme#inspect) |
| [`wordpress/search-plugins`](../models/wordpress/search-plugins.md) | Discovering WordPress plugins by keyword, tag, or curated browse feed (popular, featured, updated, new) with install counts, ratings, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wordpress%2Fsearch-plugins#inspect) |
| [`wordpress/search-themes`](../models/wordpress/search-themes.md) | Finding WordPress themes by keyword, tag, or browse feed (popular, featured, new, updated) with version, rating, preview URL, and PHP/WP… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=wordpress%2Fsearch-themes#inspect) |

## Quick start

[Preview `wordpress/get-core-releases` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wordpress%2Fget-core-releases) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wordpress/get-core-releases"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
