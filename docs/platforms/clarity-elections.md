# Clarity Elections API: 4 endpoints with pricing and code examples

Call 4 Clarity Elections endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`clarity-elections/get-contest-details`](../models/clarity-elections/get-contest-details.md) | Where a candidate or ballot question is winning or losing inside a county or state, precinct-level margins, or which counties have not… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=clarity-elections%2Fget-contest-details#inspect) |
| [`clarity-elections/get-results`](../models/clarity-elections/get-results.md) | Election-night or canvass results for a county or state on Clarity, including down-ballot and local races (city council, school board,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=clarity-elections%2Fget-results#inspect) |
| [`clarity-elections/latest`](../models/clarity-elections/latest.md) | Polling official election-night results pages for updates: Iowa and Colorado statewide by default (open 2026 Senate and governor seats in… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=clarity-elections%2Flatest#inspect) |
| [`clarity-elections/list-elections`](../models/clarity-elections/list-elections.md) | List past and current elections published on Clarity ENR portals by state, county, or results URL to retrieve election IDs and event dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=clarity-elections%2Flist-elections#inspect) |

## Quick start

[Preview `clarity-elections/get-contest-details` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=clarity-elections%2Fget-contest-details) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/get-contest-details", "contest_id": "9"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
