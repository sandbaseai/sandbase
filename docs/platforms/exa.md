# Exa API: 3 endpoints with pricing and code examples

Call 3 Exa endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`exa/answer`](../models/exa/answer.md) | Returns direct answers and cited web sources for a given query. Supports custom retrieval modes, optional full page text, and structured… | [$0.0075 per call](https://sandbaseai.github.io/cli/?model=exa%2Fanswer#inspect) |
| [`exa/contents`](../models/exa/contents.md) | Extract clean page contents for a list of URLs: full text, highlights, AI summaries and metadata, from cache or with a live crawl. | [$0.0045 per call](https://sandbaseai.github.io/cli/?model=exa%2Fcontents#inspect) |
| [`exa/search`](../models/exa/search.md) | Neural web search for AI apps and agents. Ask in natural language and get the most relevant pages, with optional highlights, summaries or… | [$0.0105 per call](https://sandbaseai.github.io/cli/?model=exa%2Fsearch#inspect) |

## Quick start

[Preview `exa/answer` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=exa%2Fanswer) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "exa/answer", "query": "Which manufacturers had the top three global EV sales in 2025?"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
