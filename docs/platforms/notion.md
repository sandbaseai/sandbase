# Notion API: 15 endpoints with pricing and code examples

Call 15 Notion endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`notion/api-changelog`](../models/notion/api-changelog.md) | To check when a Notion API, SDK or Notion MCP change shipped, or what changed since a date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fapi-changelog#inspect) |
| [`notion/get-blog-post`](../models/notion/get-blog-post.md) | To read a Notion announcement or leadership post with proof of who wrote it and when (for example the post introducing Notion's CTO), or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fget-blog-post#inspect) |
| [`notion/get-page`](../models/notion/get-page.md) | To read Notion API reference pages (endpoints, objects, errors, limits), developer guides, Notion MCP, CLI and Workers docs, or the API… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fget-page#inspect) |
| [`notion/get-pricing`](../models/notion/get-pricing.md) | To answer what Notion costs, compare plans, or check plan limits (file uploads, page history, guests, AI features, admin and security… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fget-pricing#inspect) |
| [`notion/get-release`](../models/notion/get-release.md) | To read what a Notion release contains, feature by feature. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fget-release#inspect) |
| [`notion/get-template`](../models/notion/get-template.md) | To read what a Notion template contains and who made it, or to monitor a template for updates (`updated_at`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fget-template#inspect) |
| [`notion/help-article`](../models/notion/help-article.md) | To read how a Notion product feature works (databases, views, formulas, sharing, permissions, Notion AI, MCP, billing and plans) from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fhelp-article#inspect) |
| [`notion/help-category`](../models/notion/help-category.md) | To list the help articles on one topic area with their titles (for example `security-and-privacy`, `plans-billing-and-payment`,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fhelp-category#inspect) |
| [`notion/list-blog-posts`](../models/notion/list-blog-posts.md) | To find Notion announcements, leadership posts (for example new executives on topic `notion-hq` or `q: cto`), engineering posts or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Flist-blog-posts#inspect) |
| [`notion/list-help-articles`](../models/notion/list-help-articles.md) | To search the help center by topic (for example `q: database`), to find a slug before help_article, or to see which help pages changed… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Flist-help-articles#inspect) |
| [`notion/list-help-categories`](../models/notion/list-help-categories.md) | To browse the help center by area, or to find the category slug for help_category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Flist-help-categories#inspect) |
| [`notion/list-pages`](../models/notion/list-pages.md) | To discover every Notion developer docs page, or the pages of one area such as the API reference, webhooks, Notion MCP, CLI or Workers,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Flist-pages#inspect) |
| [`notion/list-releases`](../models/notion/list-releases.md) | To see what Notion shipped recently or when a product feature was announced. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Flist-releases#inspect) |
| [`notion/list-templates`](../models/notion/list-templates.md) | To browse Notion templates for a use case (`projects`, `work`, `school`, `personal`, `ai-skills`, subcategory slugs) or to watch a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Flist-templates#inspect) |
| [`notion/search-docs`](../models/notion/search-docs.md) | To find which Notion API or developer docs page and section covers a topic (data sources, filters, webhooks, OAuth, rate limits, MCP tools). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=notion%2Fsearch-docs#inspect) |

## Quick start

[Preview `notion/api-changelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=notion%2Fapi-changelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "notion/api-changelog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
