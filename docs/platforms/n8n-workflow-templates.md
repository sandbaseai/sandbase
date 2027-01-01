# n8n Workflow Templates API: 4 endpoints with pricing and code examples

Call 4 n8n Workflow Templates endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`n8n/get-template`](../models/n8n/get-template.md) | Inspecting a specific n8n workflow template after finding its ID via search_templates or a n8n.io/workflows/<id> URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=n8n%2Fget-template#inspect) |
| [`n8n/list-categories`](../models/n8n/list-categories.md) | Discovering valid category names to pass to search_templates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=n8n%2Flist-categories#inspect) |
| [`n8n/list-collections`](../models/n8n/list-collections.md) | Browsing official curated n8n template bundles such as n8n Key Concepts or Advanced AI. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=n8n%2Flist-collections#inspect) |
| [`n8n/search-templates`](../models/n8n/search-templates.md) | Finding n8n automation workflows, AI agent templates, RAG pipelines, or integration blueprints. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=n8n%2Fsearch-templates#inspect) |

## Quick start

[Preview `n8n/get-template` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=n8n%2Fget-template) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "n8n/get-template", "id": 11807}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
