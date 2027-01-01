# Chrome Web Store API: 1 endpoints with pricing and code examples

Call 1 Chrome Web Store endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`chrome-web-store/search`](../models/chrome-web-store/search.md) | Search extensions and themes on the Chrome Web Store using keywords and filter parameters. Returns item metadata including ratings, user… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=chrome-web-store%2Fsearch#inspect) |

## Quick start

[Preview `chrome-web-store/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=chrome-web-store%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "chrome-web-store/search", "q": "adblock"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
