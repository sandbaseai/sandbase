# Vercel API: 10 endpoints with pricing and code examples

Call 10 Vercel endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vercel/changelog`](../models/vercel/changelog.md) | To see what Vercel shipped recently or find when a feature launched; read a full entry with `get_page` using `changelog/<slug>`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Fchangelog#inspect) |
| [`vercel/get-ai-gateway-model`](../models/vercel/get-ai-gateway-model.md) | To read details, pricing and usage guidance for a specific AI Gateway model. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Fget-ai-gateway-model#inspect) |
| [`vercel/get-page`](../models/vercel/get-page.md) | To read Vercel documentation, a KB guide, a blog post, a changelog entry or a template's README. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Fget-page#inspect) |
| [`vercel/get-pricing`](../models/vercel/get-pricing.md) | To answer what a Vercel plan costs, what usage is included (CDN requests, data transfer, function CPU, ISR, Blob, Sandbox, builds) and the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Fget-pricing#inspect) |
| [`vercel/list-ai-gateway-models`](../models/vercel/list-ai-gateway-models.md) | To compare AI Gateway models and prices, or find which models a provider serves; read one model's page with `get_ai_gateway_model`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Flist-ai-gateway-models#inspect) |
| [`vercel/list-blog-posts`](../models/vercel/list-blog-posts.md) | To find Vercel blog posts on a topic or from a period; read one with `get_page` using the returned `path`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Flist-blog-posts#inspect) |
| [`vercel/list-marketplace-integrations`](../models/vercel/list-marketplace-integrations.md) | To find which databases, AI, observability, auth, CMS or commerce services integrate with Vercel; product pages under /marketplace/ have… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Flist-marketplace-integrations#inspect) |
| [`vercel/list-rest-api-endpoints`](../models/vercel/list-rest-api-endpoints.md) | To find the Vercel REST API endpoint for a task (deployments, projects, domains, env vars), then read its parameters with `get_page` using… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Flist-rest-api-endpoints#inspect) |
| [`vercel/list-templates`](../models/vercel/list-templates.md) | To find a deployable Vercel starter for a framework or use case; read its README, repository and deploy link with `get_page` using the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Flist-templates#inspect) |
| [`vercel/search-docs`](../models/vercel/search-docs.md) | To find the right Vercel docs page for a topic (functions, ISR, domains, AI Gateway, Sandbox, REST API endpoints), then read it with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=vercel%2Fsearch-docs#inspect) |

## Quick start

[Preview `vercel/changelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vercel%2Fchangelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vercel/changelog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
