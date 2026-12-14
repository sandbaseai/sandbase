# CourtListener API: 4 endpoints with pricing and code examples

Call 4 CourtListener endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`courtlistener/courts-courts`](../models/courtlistener/courts-courts.md) | List the courts CourtListener indexes, with their ids for the court filter of the search functions. | about $0.01 per call |
| [`courtlistener/dockets-docket-entries`](../models/courtlistener/dockets-docket-entries.md) | List the most recent docket entries of one federal PACER docket identified by its CourtListener docket_id (from search_dockets), oldest… | about $0.01 per call |
| [`courtlistener/dockets-search-dockets`](../models/courtlistener/dockets-search-dockets.md) | Search federal PACER dockets (RECAP archive) on CourtListener by party name, attorney, case name, docket number, judge, nature of suit,… | about $0.01 per call |
| [`courtlistener/opinions-search-opinions`](../models/courtlistener/opinions-search-opinions.md) | Search published case law (opinions) from federal and state courts on CourtListener by full text, citation, case name, judge, docket… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "courtlistener/courts-courts"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
