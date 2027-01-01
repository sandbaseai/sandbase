# Supreme Court of India API: 4 endpoints with pricing and code examples

Call 4 Supreme Court of India endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sci-gov-in/list-judges`](../models/sci-gov-in/list-judges.md) | Retrieving the current roster of the Chief Justice of India and Supreme Court judges. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sci-gov-in%2Flist-judges#inspect) |
| [`sci-gov-in/list-latest-orders`](../models/sci-gov-in/list-latest-orders.md) | Monitoring recent Supreme Court of India judgments and daily orders or filtering them by party name, diary number, or type. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sci-gov-in%2Flist-latest-orders#inspect) |
| [`sci-gov-in/list-notices`](../models/sci-gov-in/list-notices.md) | Checking Supreme Court registry notices, administrative circulars, practice directions, and advisories. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sci-gov-in%2Flist-notices#inspect) |
| [`sci-gov-in/list-press-releases`](../models/sci-gov-in/list-press-releases.md) | Monitoring Supreme Court of India announcements, conferences, and official press releases. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sci-gov-in%2Flist-press-releases#inspect) |

## Quick start

[Preview `sci-gov-in/list-judges` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sci-gov-in%2Flist-judges) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sci-gov-in/list-judges"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
