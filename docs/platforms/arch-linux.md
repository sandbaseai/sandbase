# Arch Linux API: 4 endpoints with pricing and code examples

Call 4 Arch Linux endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`archlinux/get-news-article`](../models/archlinux/get-news-article.md) | Reading the full text of a specific Arch Linux news announcement or manual intervention guide. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archlinux%2Fget-news-article#inspect) |
| [`archlinux/get-package`](../models/archlinux/get-package.md) | Inspecting detailed metadata and dependencies for a specific official Arch Linux package. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archlinux%2Fget-package#inspect) |
| [`archlinux/list-news`](../models/archlinux/list-news.md) | Checking latest Arch Linux announcements, breaking upgrade notices, and manual intervention steps. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archlinux%2Flist-news#inspect) |
| [`archlinux/search-packages`](../models/archlinux/search-packages.md) | Finding official Arch Linux packages by keyword, repository, architecture, or maintainer. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=archlinux%2Fsearch-packages#inspect) |

## Quick start

[Preview `archlinux/get-news-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=archlinux%2Fget-news-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "archlinux/get-news-article", "url": "https://archlinux.org/news/delays-in-onboarding/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
