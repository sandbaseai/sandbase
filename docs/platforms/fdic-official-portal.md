# FDIC Official Portal API: 4 endpoints with pricing and code examples

Call 4 FDIC Official Portal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fdic/get-fil`](../models/fdic/get-fil.md) | Reading the full contents of a specific Financial Institution Letter discovered via list_fils. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fdic%2Fget-fil#inspect) |
| [`fdic/list-failed-banks`](../models/fdic/list-failed-banks.md) | Checking recent FDIC bank failures, acquiring institutions, closing dates, and links to failed bank resolution pages. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fdic%2Flist-failed-banks#inspect) |
| [`fdic/list-fils`](../models/fdic/list-fils.md) | Tracking new FDIC supervisory guidance, rulemaking notices, reporting forms, and compliance directives addressed to insured institutions. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fdic%2Flist-fils#inspect) |
| [`fdic/list-press-releases`](../models/fdic/list-press-releases.md) | Monitoring FDIC enforcement announcements, board approvals, deposit insurance decisions, and agency press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=fdic%2Flist-press-releases#inspect) |

## Quick start

[Preview `fdic/get-fil` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fdic%2Fget-fil) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fdic/get-fil", "path": "/news/financial-institution-letters/2026/genius-act-reporting-forms-and-instructions-fdic-supervised"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
