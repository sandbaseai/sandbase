# Zapier App Integration Directory API: 4 endpoints with pricing and code examples

Call 4 Zapier App Integration Directory endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zapier/get-app`](../models/zapier/get-app.md) | Look up Zapier directory metadata for an app using its slug. Return category tags, developer documentation links, release flags, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=zapier%2Fget-app#inspect) |
| [`zapier/get-app-integrations`](../models/zapier/get-app-integrations.md) | Checking exactly which triggers, report actions, search actions, and pre-built Zap templates an app supports on Zapier. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=zapier%2Fget-app-integrations#inspect) |
| [`zapier/list-apps`](../models/zapier/list-apps.md) | Discovering Zapier-supported apps, checking popularity/usage counts, or listing apps in a specific category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=zapier%2Flist-apps#inspect) |
| [`zapier/list-categories`](../models/zapier/list-categories.md) | Finding valid category slugs to pass to list_apps. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=zapier%2Flist-categories#inspect) |

## Quick start

[Preview `zapier/get-app` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zapier%2Fget-app) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zapier/get-app", "slug": "google-sheets"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
