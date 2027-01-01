# Claude Developer Platform docs API: 8 endpoints with pricing and code examples

Call 8 Claude Developer Platform docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`platform-claude/get-api-endpoint`](../models/platform-claude/get-api-endpoint.md) | Get structured documentation and parameter schemas for Claude endpoints by providing an HTTP method and route path, with an optional… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Fget-api-endpoint#inspect) |
| [`platform-claude/get-model`](../models/platform-claude/get-model.md) | For a structured overview of one model (for example Claude Haiku 5.5: pricing, context window, availability, parameter restrictions). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Fget-model#inspect) |
| [`platform-claude/get-page`](../models/platform-claude/get-page.md) | To read official guidance such as vision or PDF input limits, thinking and effort, or a model's migration guide, ideally one section at a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Fget-page#inspect) |
| [`platform-claude/list-models`](../models/platform-claude/list-models.md) | To compare current Claude models, find a model ID for a platform, or check context window, output limit, effort default and price at a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Flist-models#inspect) |
| [`platform-claude/model-deprecations`](../models/platform-claude/model-deprecations.md) | To check whether a model is deprecated or retired, when it retires, what replaces it, or which request parameters are deprecated. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Fmodel-deprecations#inspect) |
| [`platform-claude/model-pricing`](../models/platform-claude/model-pricing.md) | To answer what a Claude model costs per million tokens, including caching and batch discounts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Fmodel-pricing#inspect) |
| [`platform-claude/release-notes`](../models/platform-claude/release-notes.md) | To find when an API feature, model or parameter change shipped, or what changed recently. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Frelease-notes#inspect) |
| [`platform-claude/search-docs`](../models/platform-claude/search-docs.md) | To find the official page for a Claude API topic (thinking budgets, sampling parameters, vision, PDF input, tool use, prompt caching,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=platform-claude%2Fsearch-docs#inspect) |

## Quick start

[Preview `platform-claude/get-api-endpoint` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=platform-claude%2Fget-api-endpoint) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "platform-claude/get-api-endpoint", "method": "GET", "path": "/v1/models/{model_id}"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
