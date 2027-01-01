# Claude Code Docs API: 5 endpoints with pricing and code examples

Call 5 Claude Code Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`claude-code-docs/changelog`](../models/claude-code-docs/changelog.md) | To check when a Claude Code feature, flag or fix shipped, or what changed since a given version. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-code-docs%2Fchangelog#inspect) |
| [`claude-code-docs/config-reference`](../models/claude-code-docs/config-reference.md) | To enumerate settings keys, hook events, environment variables or SKILL.md / subagent frontmatter fields, then read details with get_page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-code-docs%2Fconfig-reference#inspect) |
| [`claude-code-docs/get-page`](../models/claude-code-docs/get-page.md) | To read primary Claude Code documentation such as hooks, memory (CLAUDE.md), skills, settings, permissions, headless mode and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-code-docs%2Fget-page#inspect) |
| [`claude-code-docs/list-pages`](../models/claude-code-docs/list-pages.md) | To discover every Claude Code docs page, or the pages of one area such as Agent SDK, Plugins or Configuration, before reading them with… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-code-docs%2Flist-pages#inspect) |
| [`claude-code-docs/search-docs`](../models/claude-code-docs/search-docs.md) | To find which Claude Code docs page and section covers a topic (hooks, permissions, settings, headless mode, authentication, the Agent SDK). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=claude-code-docs%2Fsearch-docs#inspect) |

## Quick start

[Preview `claude-code-docs/changelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=claude-code-docs%2Fchangelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/changelog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
