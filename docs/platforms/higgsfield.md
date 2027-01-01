# Higgsfield API: 5 endpoints with pricing and code examples

Call 5 Higgsfield endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`higgsfield/get-blog-post`](../models/higgsfield/get-blog-post.md) | Get Markdown text, metadata, headings, and structured FAQs from a Higgsfield blog post URL, with an optional character limit to truncate… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=higgsfield%2Fget-blog-post#inspect) |
| [`higgsfield/get-changelog`](../models/higgsfield/get-changelog.md) | To see what Higgsfield shipped recently, when a model became available, or whether a feature is on Higgsfield MCP. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=higgsfield%2Fget-changelog#inspect) |
| [`higgsfield/get-help-article`](../models/higgsfield/get-help-article.md) | Pull Higgsfield help-center articles in Markdown using a target URL. Retrieve structured metadata, body text, section headings, links, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=higgsfield%2Fget-help-article#inspect) |
| [`higgsfield/get-pricing`](../models/higgsfield/get-pricing.md) | To answer what Higgsfield costs, which plan includes a model, how many credits a Kling, Seedance, Veo or Nano Banana generation uses, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=higgsfield%2Fget-pricing#inspect) |
| [`higgsfield/list-blog-posts`](../models/higgsfield/list-blog-posts.md) | List Higgsfield blog post metadata including titles, URLs, and dates. Filter articles by category or search terms with offset-based… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=higgsfield%2Flist-blog-posts#inspect) |

## Quick start

[Preview `higgsfield/get-blog-post` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=higgsfield%2Fget-blog-post) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "higgsfield/get-blog-post", "url": "https://higgsfield.ai/blog/higgsfield-vs-runway-2026"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
