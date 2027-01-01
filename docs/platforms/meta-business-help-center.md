# Meta Business Help Center API: 2 endpoints with pricing and code examples

Call 2 Meta Business Help Center endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`facebook/get-help-article`](../models/facebook/get-help-article.md) | Pull Meta Business Help Center articles in Markdown format with breadcrumbs, links, and sidebar topics using an article ID or page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=facebook%2Fget-help-article#inspect) |
| [`facebook/search-help`](../models/facebook/search-help.md) | To find the Meta Business Help Center article that answers an ads, Pixel, Business Manager, Page, commerce or billing question, before… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=facebook%2Fsearch-help#inspect) |

## Quick start

[Preview `facebook/get-help-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=facebook%2Fget-help-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "facebook/get-help-article", "id": "112167992830700"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
