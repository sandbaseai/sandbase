# Claude Code Docs API: 5 endpoints with pricing and code examples

Call 5 Claude Code Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`claude-code-docs/changelog`](../models/claude-code-docs/changelog.md) | To check when a Claude Code feature, flag or fix shipped, or what changed since a given version. | about $0.01 per call |
| [`claude-code-docs/config-reference`](../models/claude-code-docs/config-reference.md) | To enumerate settings keys, hook events, environment variables or SKILL.md / subagent frontmatter fields, then read details with get_page. | about $0.01 per call |
| [`claude-code-docs/get-page`](../models/claude-code-docs/get-page.md) | To read primary Claude Code documentation such as hooks, memory (CLAUDE.md), skills, settings, permissions, headless mode and… | about $0.01 per call |
| [`claude-code-docs/list-pages`](../models/claude-code-docs/list-pages.md) | To discover every Claude Code docs page, or the pages of one area such as Agent SDK, Plugins or Configuration, before reading them with… | about $0.01 per call |
| [`claude-code-docs/search-docs`](../models/claude-code-docs/search-docs.md) | To find which Claude Code docs page and section covers a topic (hooks, permissions, settings, headless mode, authentication, the Agent SDK). | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "claude-code-docs/changelog"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
