# Model Context Protocol Docs API: 4 endpoints with pricing and code examples

Call 4 Model Context Protocol Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`modelcontextprotocol/get-doc`](../models/modelcontextprotocol/get-doc.md) | Reading the full Markdown content, title, and section headings of an MCP doc, specification, or SEP page by path or full URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modelcontextprotocol%2Fget-doc#inspect) |
| [`modelcontextprotocol/list-docs`](../models/modelcontextprotocol/list-docs.md) | Browsing the full MCP documentation index or filtering pages by section (docs, specification, seps, community, registry, extensions) or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modelcontextprotocol%2Flist-docs#inspect) |
| [`modelcontextprotocol/list-spec-versions`](../models/modelcontextprotocol/list-spec-versions.md) | List all Model Context Protocol specification releases and drafts with Markdown URLs and page counts. No query parameters or request body… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modelcontextprotocol%2Flist-spec-versions#inspect) |
| [`modelcontextprotocol/search-docs`](../models/modelcontextprotocol/search-docs.md) | Finding relevant MCP specification sections, transport details, OAuth/authorization guides, or SDK docs by natural-language or keyword… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=modelcontextprotocol%2Fsearch-docs#inspect) |

## Quick start

[Preview `modelcontextprotocol/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=modelcontextprotocol%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "modelcontextprotocol/get-doc", "path": "/docs/getting-started/intro.md"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
