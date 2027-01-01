# US OMB OIRA Regulatory Review API: 4 endpoints with pricing and code examples

Call 4 US OMB OIRA Regulatory Review endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`reginfo/get-review-by-rin`](../models/reginfo/get-review-by-rin.md) | Look up OMB OIRA regulatory review records and status using a Regulation Identifier Number, with an optional year to retrieve historical… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=reginfo%2Fget-review-by-rin#inspect) |
| [`reginfo/list-agency-summary`](../models/reginfo/list-agency-summary.md) | Getting a breakdown of which federal agencies have the most rules pending OIRA review or completed in the last 30 days. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=reginfo%2Flist-agency-summary#inspect) |
| [`reginfo/list-completed-reviews`](../models/reginfo/list-completed-reviews.md) | Checking recently concluded OIRA reviews, decisions (Consistent without Change, Consistent with Change, Withdrawn), completion dates, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=reginfo%2Flist-completed-reviews#inspect) |
| [`reginfo/list-pending-reviews`](../models/reginfo/list-pending-reviews.md) | Tracking pending US federal rules under OIRA review, filterable by 4-digit agency code, rulemaking stage, economic significance, or title… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=reginfo%2Flist-pending-reviews#inspect) |

## Quick start

[Preview `reginfo/get-review-by-rin` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=reginfo%2Fget-review-by-rin) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reginfo/get-review-by-rin", "rin": "0331-AA10"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
