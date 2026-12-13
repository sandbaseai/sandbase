# Clarity Elections API: 2 endpoints with pricing and code examples

Call 2 Clarity Elections endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`clarity-elections/latest`](../models/clarity-elections/latest.md) | Polling official election-night results pages for updates: Iowa and Colorado statewide by default (open 2026 Senate and governor seats in… | $0.002 per call |
| [`clarity-elections/list-elections`](../models/clarity-elections/list-elections.md) | Find the election id of a county's or state's election (e.g. | $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clarity-elections/latest"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
