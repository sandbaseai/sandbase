# Slack Developer Documentation API: 4 endpoints with pricing and code examples

Call 4 Slack Developer Documentation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`slack/get-doc`](../models/slack/get-doc.md) | Get Slack developer documentation in Markdown with parsed metadata and section headings using a Web API method, relative doc path, or full… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=slack%2Fget-doc#inspect) |
| [`slack/list-blog-posts`](../models/slack/list-blog-posts.md) | To browse or search tutorials, engineering articles, and announcements on slack.dev. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=slack%2Flist-blog-posts#inspect) |
| [`slack/list-changelog`](../models/slack/list-changelog.md) | To check recent Slack API changes, deprecations, and developer platform announcements. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=slack%2Flist-changelog#inspect) |
| [`slack/search-docs`](../models/slack/search-docs.md) | To find Slack Web API method docs, Events API specs, Bolt SDK guides, Block Kit docs, or changelog pages by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=slack%2Fsearch-docs#inspect) |

## Quick start

[Preview `slack/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=slack%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "slack/get-doc", "method": "chat.postMessage"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
