# Banco de México SIE statistics API: 4 endpoints with pricing and code examples

Call 4 Banco de México SIE statistics endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`banxico-org-mx/fix-rate`](../models/banxico-org-mx/fix-rate.md) | Official USD/MXN reference rate for a date, a range or the latest day. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banxico-org-mx%2Ffix-rate#inspect) |
| [`banxico-org-mx/policy-announcements`](../models/banxico-org-mx/policy-announcements.md) | When Banxico's Board decided, what it decided and the statement text link; pair with target_rate for the levels in force. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banxico-org-mx%2Fpolicy-announcements#inspect) |
| [`banxico-org-mx/series`](../models/banxico-org-mx/series.md) | Any Banxico SIE indicator by its series id (find ids in the SIE catalogue). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banxico-org-mx%2Fseries#inspect) |
| [`banxico-org-mx/target-rate`](../models/banxico-org-mx/target-rate.md) | Mexico's policy rate now, on a date, or its history of hikes and cuts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=banxico-org-mx%2Ftarget-rate#inspect) |

## Quick start

[Preview `banxico-org-mx/fix-rate` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=banxico-org-mx%2Ffix-rate) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "banxico-org-mx/fix-rate"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
