# National Labor Relations Board API: 3 endpoints with pricing and code examples

Call 3 National Labor Relations Board endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nlrb/get-case`](../models/nlrb/get-case.md) | Inspecting an NLRB case docket, filing date, status, assigned region, docket filings, and participants. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlrb%2Fget-case#inspect) |
| [`nlrb/list-board-decisions`](../models/nlrb/list-board-decisions.md) | Browsing recent National Labor Relations Board published decisions or filtering them by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlrb%2Flist-board-decisions#inspect) |
| [`nlrb/search-cases`](../models/nlrb/search-cases.md) | Finding NLRB cases involving a specific company, union, or case number. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nlrb%2Fsearch-cases#inspect) |

## Quick start

[Preview `nlrb/get-case` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nlrb%2Fget-case) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nlrb/get-case", "case_number": "03-CA-306479"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
