# Lobbying Disclosure Act filings API: 8 endpoints with pricing and code examples

Call 8 Lobbying Disclosure Act filings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lda/get-client`](../models/lda/get-client.md) | You have a client_id and need that client record and its registrant. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fget-client#inspect) |
| [`lda/get-contribution-report`](../models/lda/get-contribution-report.md) | You have an LD-203 report UUID or link and need its itemized contributions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fget-contribution-report#inspect) |
| [`lda/get-filing`](../models/lda/get-filing.md) | You have a filing UUID or an lda.gov filing link and need its full contents. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fget-filing#inspect) |
| [`lda/get-registrant`](../models/lda/get-registrant.md) | You have a registrant_id and need the registrant's record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fget-registrant#inspect) |
| [`lda/search-clients`](../models/lda/search-clients.md) | Find which firms lobby for a company, or resolve a client to client_id values for search_filings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fsearch-clients#inspect) |
| [`lda/search-contributions`](../models/lda/search-contributions.md) | Which members of Congress a lobbyist or firm gave to, contributions to a campaign committee by registered lobbyists, a firm's PAC giving. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fsearch-contributions#inspect) |
| [`lda/search-filings`](../models/lda/search-filings.md) | Who lobbies for a company or on an issue, how much a client paid a firm in a year, which firms or lobbyists worked a bill topic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fsearch-filings#inspect) |
| [`lda/search-registrants`](../models/lda/search-registrants.md) | Resolve a lobbying firm or in-house organization to its registrant_id before searching filings or contributions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lda%2Fsearch-registrants#inspect) |

## Quick start

[Preview `lda/get-client` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lda%2Fget-client) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lda/get-client", "client_id": 52683}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
