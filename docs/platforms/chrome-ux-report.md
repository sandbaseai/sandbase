# Chrome UX Report API: 2 endpoints with pricing and code examples

Call 2 Chrome UX Report endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`crux/current`](../models/crux/current.md) | Real-user Core Web Vitals from Chrome users for a website origin or a single page URL: p75 LCP, INP, CLS, FCP, and TTFB, each rated good,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=crux%2Fcurrent#inspect) |
| [`crux/history`](../models/crux/history.md) | Weekly trend of real-user Core Web Vitals for a website origin or page URL from the Chrome UX Report History API: p75 LCP, INP, CLS, FCP,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=crux%2Fhistory#inspect) |

## Quick start

[Preview `crux/current` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=crux%2Fcurrent) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crux/current", "origin": "https://www.google.com"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
