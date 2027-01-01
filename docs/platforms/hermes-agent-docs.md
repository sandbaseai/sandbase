# Hermes Agent Docs API: 6 endpoints with pricing and code examples

Call 6 Hermes Agent Docs endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nousresearch/changelog`](../models/nousresearch/changelog.md) | To see what changed in the latest Hermes Agent releases or read the notes of a recent version. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nousresearch%2Fchangelog#inspect) |
| [`nousresearch/get-page`](../models/nousresearch/get-page.md) | To read primary Hermes Agent documentation: install and change, CLI and TUI, config.yaml, model providers, memory, skills, cron, the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nousresearch%2Fget-page#inspect) |
| [`nousresearch/list-pages`](../models/nousresearch/list-pages.md) | To browse what the Hermes Agent docs cover, or to find a page path for get_page when you know roughly what it is called. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nousresearch%2Flist-pages#inspect) |
| [`nousresearch/overview`](../models/nousresearch/overview.md) | When an agent has the Hermes Agent homepage or the Hermes Desktop page and needs what Hermes Agent is, how to install it (curl or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nousresearch%2Foverview#inspect) |
| [`nousresearch/plugins`](../models/nousresearch/plugins.md) | To find a Hermes plugin for a job (memory provider, web search, voice, desktop theme), check who maintains it and how to install it, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nousresearch%2Fplugins#inspect) |
| [`nousresearch/search-docs`](../models/nousresearch/search-docs.md) | To find which Hermes Agent docs page and section covers a topic (installation, configuration, providers, memory, skills, cron, messaging… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nousresearch%2Fsearch-docs#inspect) |

## Quick start

[Preview `nousresearch/changelog` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nousresearch%2Fchangelog) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nousresearch/changelog"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
