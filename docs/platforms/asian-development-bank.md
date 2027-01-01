# Asian Development Bank API: 4 endpoints with pricing and code examples

Call 4 Asian Development Bank endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`adb/list-news`](../models/adb/list-news.md) | Checking recent ADB press releases, institutional announcements, or blog analysis. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=adb%2Flist-news#inspect) |
| [`adb/list-procurement-notices`](../models/adb/list-procurement-notices.md) | Monitoring ADB procurement notices, invitations for bids, and tender opportunities. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=adb%2Flist-procurement-notices#inspect) |
| [`adb/list-projects`](../models/adb/list-projects.md) | Tracking ADB sovereign and non-sovereign loans, grants, and technical assistance projects. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=adb%2Flist-projects#inspect) |
| [`adb/list-publications`](../models/adb/list-publications.md) | Monitoring newly published ADB economic reports, country diagnostics, and policy briefs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=adb%2Flist-publications#inspect) |

## Quick start

[Preview `adb/list-news` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=adb%2Flist-news) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "adb/list-news"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
