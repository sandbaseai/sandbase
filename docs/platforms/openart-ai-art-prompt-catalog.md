# OpenArt AI Art & Prompt Catalog API: 4 endpoints with pricing and code examples

Call 4 OpenArt AI Art & Prompt Catalog endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openart/get-article`](../models/openart/get-article.md) | Reading a specific OpenArt blog article, workflow tutorial, or prompt guide. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openart%2Fget-article#inspect) |
| [`openart/get-model`](../models/openart/get-model.md) | Reading full details, usage steps, and FAQs for a specific AI model on OpenArt. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openart%2Fget-model#inspect) |
| [`openart/list-models`](../models/openart/list-models.md) | Search AI models across OpenArt's catalog with query and limit filters. Get model display names, canonical URLs, unique slugs, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openart%2Flist-models#inspect) |
| [`openart/search-catalog`](../models/openart/search-catalog.md) | Finding OpenArt blog posts, prompt guides, workflows, or feature pages by keyword and category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openart%2Fsearch-catalog#inspect) |

## Quick start

[Preview `openart/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openart%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openart/get-article", "slug": "how-to-make-animated-cartoon-videos-with-claude"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
