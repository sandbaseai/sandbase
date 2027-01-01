# DEV Community API: 3 endpoints with pricing and code examples

Call 3 DEV Community endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dev-to/get-article`](../models/dev-to/get-article.md) | When given a dev.to article link (https://dev.to/{user}/{slug}, including organization paths like https://dev.to/aws-builders/...) and you… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dev-to%2Fget-article#inspect) |
| [`dev-to/get-comments`](../models/dev-to/get-comments.md) | Get hierarchical comment threads for any dev.to article by passing an article ID, full article URL, or an author username and slug. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dev-to%2Fget-comments#inspect) |
| [`dev-to/list-articles`](../models/dev-to/list-articles.md) | To find recent or top dev.to posts on a topic (tag=rust), everything a writer or organization (username=aws-builders) published, or to… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=dev-to%2Flist-articles#inspect) |

## Quick start

[Preview `dev-to/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dev-to%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dev-to/get-article", "url": "https://dev.to/arshtechpro/orca-explained-the-agent-development-environment-for-running-ai-coding-agents-in-parallel-440n"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
