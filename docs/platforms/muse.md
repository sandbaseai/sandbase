# Muse API: 3 endpoints with pricing and code examples

Call 3 Muse endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`muse/get-page`](../models/muse/get-page.md) | Reading a specific Muse blog post or product/business/security page by relative path or muse.ai URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=muse%2Fget-page#inspect) |
| [`muse/list-blog-posts`](../models/muse/list-blog-posts.md) | Reading Muse engineering, safety, security, and Personal Agent Protocol (Poppy) announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=muse%2Flist-blog-posts#inspect) |
| [`muse/list-pages`](../models/muse/list-pages.md) | Discovering public product, business, security, support, policy, and blog URLs on muse.ai. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=muse%2Flist-pages#inspect) |

## Quick start

[Preview `muse/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=muse%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "muse/get-page", "path": "business"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
