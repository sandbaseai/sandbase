# gov.br API: 3 endpoints with pricing and code examples

Call 3 gov.br endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gov-br/list-agencies`](../models/gov-br/list-agencies.md) | Search Brazilian federal agency portals hosted on gov.br with an optional query to retrieve agency names, administrative groups, URLs, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-br%2Flist-agencies#inspect) |
| [`gov-br/list-news`](../models/gov-br/list-news.md) | To see what a Brazilian federal agency or ministry has published recently (Receita Federal tax and customs news, Anvisa health-regulation… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-br%2Flist-news#inspect) |
| [`gov-br/read-page`](../models/gov-br/read-page.md) | Pull full content, metadata, and linked file attachments from any gov.br webpage by submitting a target URL and optional character limit. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gov-br%2Fread-page#inspect) |

## Quick start

[Preview `gov-br/list-agencies` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gov-br%2Flist-agencies) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-br/list-agencies"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
