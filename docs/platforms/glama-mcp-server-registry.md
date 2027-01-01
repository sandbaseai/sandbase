# Glama MCP Server Registry API: 4 endpoints with pricing and code examples

Call 4 Glama MCP Server Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`glama/get-server`](../models/glama/get-server.md) | Get metadata for an MCP server on Glama using its slug or URL. Returns the server name, description, repository link, categories, and… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=glama%2Fget-server#inspect) |
| [`glama/get-server-tools`](../models/glama/get-server-tools.md) | Use to inspect all tools exposed by an MCP server on glama.ai. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=glama%2Fget-server-tools#inspect) |
| [`glama/list-categories`](../models/glama/list-categories.md) | Use to browse available MCP server categories on glama.ai. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=glama%2Flist-categories#inspect) |
| [`glama/search-servers`](../models/glama/search-servers.md) | Start here to discover MCP servers on glama.ai and obtain namespace/slug identifiers for get_server and get_server_tools. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=glama%2Fsearch-servers#inspect) |

## Quick start

[Preview `glama/get-server` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=glama%2Fget-server) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glama/get-server", "server": "0xzapata/firecrawl-mcp-server"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
