# Atlassian Marketplace API: 7 endpoints with pricing and code examples

Call 7 Atlassian Marketplace endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`marketplace-atlassian/app`](../models/marketplace-atlassian/app.md) | Details, install counts and review counts for a known app. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Fapp#inspect) |
| [`marketplace-atlassian/category`](../models/marketplace-atlassian/category.md) | Browse a category (admin-tools, content-communication, data-analytics, project-management, software-development, ...) or a collection… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Fcategory#inspect) |
| [`marketplace-atlassian/pricing`](../models/marketplace-atlassian/pricing.md) | Pricing tiers for a known app_id (or app_key). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Fpricing#inspect) |
| [`marketplace-atlassian/reviews`](../models/marketplace-atlassian/reviews.md) | Review counts and review text for a known app_key (or app_id). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Freviews#inspect) |
| [`marketplace-atlassian/search`](../models/marketplace-atlassian/search.md) | Discovery: find apps by keyword or browse a product/hosting/vendor/tag listing. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Fsearch#inspect) |
| [`marketplace-atlassian/vendor`](../models/marketplace-atlassian/vendor.md) | Who posts an app and what else they post. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Fvendor#inspect) |
| [`marketplace-atlassian/versions`](../models/marketplace-atlassian/versions.md) | Release history for a known app_id (or app_key). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marketplace-atlassian%2Fversions#inspect) |

## Quick start

[Preview `marketplace-atlassian/app` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=marketplace-atlassian%2Fapp) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "marketplace-atlassian/app", "app_id": "1210933"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
