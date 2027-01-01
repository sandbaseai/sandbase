# ChatGPT and Codex docs API: 4 endpoints with pricing and code examples

Call 4 ChatGPT and Codex docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`learn-chatgpt/get-page`](../models/learn-chatgpt/get-page.md) | Get documentation pages as formatted Markdown with metadata and heading outlines by page slug or URL, with optional section filtering. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=learn-chatgpt%2Fget-page#inspect) |
| [`learn-chatgpt/list-changelog`](../models/learn-chatgpt/list-changelog.md) | To answer what changed in ChatGPT or Codex and when (model retirements, new features, app releases), with dates and source URLs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=learn-chatgpt%2Flist-changelog#inspect) |
| [`learn-chatgpt/list-pages`](../models/learn-chatgpt/list-pages.md) | List and search ChatGPT and Codex documentation pages by group or keyword. Retrieve page titles, descriptions, slugs, and direct URLs with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=learn-chatgpt%2Flist-pages#inspect) |
| [`learn-chatgpt/search-docs`](../models/learn-chatgpt/search-docs.md) | To find which ChatGPT or Codex page and section covers one topic (hooks, AGENTS.md, subagents, sandboxing, plugins, skills, scheduled… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=learn-chatgpt%2Fsearch-docs#inspect) |

## Quick start

[Preview `learn-chatgpt/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=learn-chatgpt%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "learn-chatgpt/get-page", "slug": "hooks"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
