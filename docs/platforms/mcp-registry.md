# MCP Registry API: 10 endpoints with pricing and code examples

Call 10 MCP Registry endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mcp-registry/mcp-spaces`](../models/mcp-registry/mcp-spaces.md) | List public Hugging Face Spaces related to Model Context Protocol (MCP) filtered by keyword and ordered by popularity, trending status, or… | [$0.026979 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fmcp-spaces#inspect) |
| [`mcp-registry/namespace-servers`](../models/mcp-registry/namespace-servers.md) | List Model Context Protocol (MCP) servers sharing a specific reverse-domain namespace prefix. Returns server metadata, remote endpoints,… | [$0.006958 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fnamespace-servers#inspect) |
| [`mcp-registry/package-servers`](../models/mcp-registry/package-servers.md) | List installable Model Context Protocol servers distributed across package managers such as npm, PyPI, and OCI. Filter results by… | [$0.006958 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fpackage-servers#inspect) |
| [`mcp-registry/recent-servers`](../models/mcp-registry/recent-servers.md) | List Model Context Protocol servers ordered by their latest modification timestamp. Pass an optional page token to retrieve subsequent… | [$0.006958 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Frecent-servers#inspect) |
| [`mcp-registry/registry-stats`](../models/mcp-registry/registry-stats.md) | Get aggregate statistics on MCP servers, including counts by transport protocol, package registry, and leading namespaces. The endpoint… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fregistry-stats#inspect) |
| [`mcp-registry/remote-servers`](../models/mcp-registry/remote-servers.md) | List remote Model Context Protocol servers accessible via network endpoints, filtered by transport protocol or search terms. | [$0.006958 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fremote-servers#inspect) |
| [`mcp-registry/search`](../models/mcp-registry/search.md) | Search Model Context Protocol servers by matching a keyword against server names, titles, and descriptions. Returns server metadata,… | [$0.006958 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fsearch#inspect) |
| [`mcp-registry/server-detail`](../models/mcp-registry/server-detail.md) | Get metadata, package installation targets, repository links, and endpoint configurations for a specified MCP server. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fserver-detail#inspect) |
| [`mcp-registry/server-versions`](../models/mcp-registry/server-versions.md) | List all historical versions of a specified Model Context Protocol server in reverse chronological order using its full server name. | [$0.007188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fserver-versions#inspect) |
| [`mcp-registry/space-detail`](../models/mcp-registry/space-detail.md) | Look up metadata and runtime status for a specific Hugging Face Space using its space identifier or URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=mcp-registry%2Fspace-detail#inspect) |

## Quick start

[Preview `mcp-registry/mcp-spaces` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mcp-registry%2Fmcp-spaces) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mcp-registry/mcp-spaces"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
