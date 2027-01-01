# Releasebot API: 4 endpoints with pricing and code examples

Call 4 Releasebot endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`releasebot/get-category`](../models/releasebot/get-category.md) | Getting recent release notes and tracked products for a specific software category such as ai-coding-assistants or browsers. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=releasebot%2Fget-category#inspect) |
| [`releasebot/get-vendor-releases`](../models/releasebot/get-vendor-releases.md) | Reading structured release notes, version numbers, summaries, and official changelog URLs for a specific vendor like 1password, anthropic,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=releasebot%2Fget-vendor-releases#inspect) |
| [`releasebot/list-categories`](../models/releasebot/list-categories.md) | List software categories tracked by Releasebot, including names, slugs, and member counts. Filter domains by keyword query and set limit… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=releasebot%2Flist-categories#inspect) |
| [`releasebot/list-latest-products`](../models/releasebot/list-latest-products.md) | Monitoring newly tracked or recently updated developer tools and SaaS products on Releasebot. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=releasebot%2Flist-latest-products#inspect) |

## Quick start

[Preview `releasebot/get-category` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=releasebot%2Fget-category) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "releasebot/get-category", "slug": "accounting-and-erp"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
