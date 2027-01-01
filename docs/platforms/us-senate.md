# US Senate API: 3 endpoints with pricing and code examples

Call 3 US Senate endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`senate/get-roll-call-vote`](../models/senate/get-roll-call-vote.md) | Inspecting how individual US Senators voted on a specific roll-call vote, along with bill/document details and official vote tallies. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=senate%2Fget-roll-call-vote#inspect) |
| [`senate/list-roll-call-votes`](../models/senate/list-roll-call-votes.md) | Browsing or searching Senate roll-call votes (bills, nominations, cloture motions) for a specific Congress and session. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=senate%2Flist-roll-call-votes#inspect) |
| [`senate/list-senators`](../models/senate/list-senators.md) | Looking up current US Senators, their party, state, Senate class, bioguide ID, office address, phone, contact form, and website. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=senate%2Flist-senators#inspect) |

## Quick start

[Preview `senate/get-roll-call-vote` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=senate%2Fget-roll-call-vote) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "senate/get-roll-call-vote", "congress": 119, "session_param": 1, "vote_number": 1}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
