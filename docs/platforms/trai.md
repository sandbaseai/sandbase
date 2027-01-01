# TRAI API: 4 endpoints with pricing and code examples

Call 4 TRAI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`trai-gov-in/list-consultations`](../models/trai-gov-in/list-consultations.md) | Tracking open and recent TRAI telecom and AI regulatory consultations. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=trai-gov-in%2Flist-consultations#inspect) |
| [`trai-gov-in/list-directions`](../models/trai-gov-in/list-directions.md) | Tracking binding TRAI directions issued to Indian telecom operators. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=trai-gov-in%2Flist-directions#inspect) |
| [`trai-gov-in/list-press-releases`](../models/trai-gov-in/list-press-releases.md) | Monitoring TRAI press releases, network quality reports, and telecom announcements in India. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=trai-gov-in%2Flist-press-releases#inspect) |
| [`trai-gov-in/list-regulations`](../models/trai-gov-in/list-regulations.md) | Reviewing Indian telecom interconnection, tariff, and licensing regulations. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=trai-gov-in%2Flist-regulations#inspect) |

## Quick start

[Preview `trai-gov-in/list-consultations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=trai-gov-in%2Flist-consultations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trai-gov-in/list-consultations"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
