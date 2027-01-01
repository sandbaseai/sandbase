# Pennsylvania General Assembly API: 4 endpoints with pricing and code examples

Call 4 Pennsylvania General Assembly endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`palegis-us/get-bill`](../models/palegis-us/get-bill.md) | Get Pennsylvania bill metadata, prime sponsor details, latest actions, and PDF links using a legislative session start year and bill… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=palegis-us%2Fget-bill#inspect) |
| [`palegis-us/list-members`](../models/palegis-us/list-members.md) | Finding Pennsylvania State Senators or Representatives by name, party, or district. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=palegis-us%2Flist-members#inspect) |
| [`palegis-us/list-roll-call-votes`](../models/palegis-us/list-roll-call-votes.md) | Tracking recent Pennsylvania House or Senate floor roll call votes and tallies. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=palegis-us%2Flist-roll-call-votes#inspect) |
| [`palegis-us/list-session-calendar`](../models/palegis-us/list-session-calendar.md) | Checking active bills scheduled on the Pennsylvania Senate or House floor calendar. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=palegis-us%2Flist-session-calendar#inspect) |

## Quick start

[Preview `palegis-us/get-bill` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=palegis-us%2Fget-bill) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "palegis-us/get-bill", "bill": "HB2892", "session_param": "2025"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
