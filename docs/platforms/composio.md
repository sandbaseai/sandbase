# Composio API: 4 endpoints with pricing and code examples

Call 4 Composio endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`composio/get-doc`](../models/composio/get-doc.md) | Reading a specific Composio developer guide, SDK quickstart, or reference page. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=composio%2Fget-doc#inspect) |
| [`composio/get-toolkit`](../models/composio/get-toolkit.md) | Inspecting a specific Composio integration's authentication options, available tool/trigger counts, and setup documentation. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=composio%2Fget-toolkit#inspect) |
| [`composio/search-docs`](../models/composio/search-docs.md) | Finding Composio SDK quickstarts, session guides, authentication docs, and MCP setup pages. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=composio%2Fsearch-docs#inspect) |
| [`composio/search-toolkits`](../models/composio/search-toolkits.md) | Finding available Composio app toolkits (such as github, slack, gmail, notion, hubspot) and their canonical documentation URLs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=composio%2Fsearch-toolkits#inspect) |

## Quick start

[Preview `composio/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=composio%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "composio/get-doc", "path": "docs/quickstart"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
