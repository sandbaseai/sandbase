# CourtListener API: 4 endpoints with pricing and code examples

Call 4 CourtListener endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`courtlistener/courts-courts`](../models/courtlistener/courts-courts.md) | List the courts CourtListener indexes, with their ids for the court filter of the search functions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courtlistener%2Fcourts-courts#inspect) |
| [`courtlistener/dockets-docket-entries`](../models/courtlistener/dockets-docket-entries.md) | List the most recent docket entries of one federal PACER docket identified by its CourtListener docket_id (from search_dockets), oldest… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courtlistener%2Fdockets-docket-entries#inspect) |
| [`courtlistener/dockets-search-dockets`](../models/courtlistener/dockets-search-dockets.md) | Search federal PACER dockets (RECAP archive) on CourtListener by party name, attorney, case name, docket number, judge, nature of suit,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courtlistener%2Fdockets-search-dockets#inspect) |
| [`courtlistener/opinions-search-opinions`](../models/courtlistener/opinions-search-opinions.md) | Search published case law (opinions) from federal and state courts on CourtListener by full text, citation, case name, judge, docket… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=courtlistener%2Fopinions-search-opinions#inspect) |

## Quick start

[Preview `courtlistener/courts-courts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=courtlistener%2Fcourts-courts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/courts-courts"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
