# South Carolina General Assembly API: 4 endpoints with pricing and code examples

Call 4 South Carolina General Assembly endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`scstatehouse/get-bill`](../models/scstatehouse/get-bill.md) | Get South Carolina legislative bill details, sponsors, action counts, and full-text links by providing a session identifier and bill number. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=scstatehouse%2Fget-bill#inspect) |
| [`scstatehouse/list-committees`](../models/scstatehouse/list-committees.md) | Finding South Carolina General Assembly committees, jurisdictions, and contact details. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=scstatehouse%2Flist-committees#inspect) |
| [`scstatehouse/list-members`](../models/scstatehouse/list-members.md) | Finding South Carolina State Senators or House Representatives by name, party, or district number. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=scstatehouse%2Flist-members#inspect) |
| [`scstatehouse/list-sessions`](../models/scstatehouse/list-sessions.md) | List South Carolina General Assembly legislative sessions with official session numbers and active year ranges using an optional record… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=scstatehouse%2Flist-sessions#inspect) |

## Quick start

[Preview `scstatehouse/get-bill` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=scstatehouse%2Fget-bill) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scstatehouse/get-bill", "bill_number": "1", "session_param": "126"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
