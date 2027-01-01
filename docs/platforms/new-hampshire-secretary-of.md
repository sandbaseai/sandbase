# New Hampshire Secretary of API: 5 endpoints with pricing and code examples

Call 5 New Hampshire Secretary of endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sos-nh/election-calendar`](../models/sos-nh/election-calendar.md) | When is the NH primary, general or town election; dates and deadlines for New Hampshire elections and candidates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-nh%2Felection-calendar#inspect) |
| [`sos-nh/election-documents`](../models/sos-nh/election-documents.md) | Find the official NH candidate list, candidate filings or primary winners documents (PDFs) for an election year; read them with a scrape… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-nh%2Felection-documents#inspect) |
| [`sos-nh/election-results-index`](../models/sos-nh/election-results-index.md) | Find links to New Hampshire election result workbooks, voter checklists, and publication status flags by election type, year, and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-nh%2Felection-results-index#inspect) |
| [`sos-nh/primary-nominees`](../models/sos-nh/primary-nominees.md) | Who won the NH Democratic or Republican primary / who is the party's nominee for an office on the New Hampshire general election ballot. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-nh%2Fprimary-nominees#inspect) |
| [`sos-nh/race-results`](../models/sos-nh/race-results.md) | NH vote counts and winners for a specific race. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sos-nh%2Frace-results#inspect) |

## Quick start

[Preview `sos-nh/election-calendar` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sos-nh%2Felection-calendar) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sos-nh/election-calendar"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
