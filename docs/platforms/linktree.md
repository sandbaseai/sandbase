# Linktree API: 1 endpoints with pricing and code examples

Call 1 Linktree endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`linktree/profile`](../models/linktree/profile.md) | Get a public Linktree page by URL: title, bio, picture, contact email, linked social accounts, and every link card with its destination. | [variable (reference: $0.0011)](https://sandbaseai.github.io/cli/?model=linktree%2Fprofile#inspect) |

## Quick start

[Preview `linktree/profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=linktree%2Fprofile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "linktree/profile", "url": "https://linktr.ee/mkbhd"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
