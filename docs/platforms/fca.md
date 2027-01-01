# FCA API: 8 endpoints with pricing and code examples

Call 8 FCA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fca-register/get-firm`](../models/fca-register/get-firm.md) | You have a firm_id or FRN (from search_firms, a controlled function or a register URL) and need the full regulatory record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Fget-firm#inspect) |
| [`fca-register/get-fund`](../models/fca-register/get-fund.md) | You have a fund_id (from search_funds, a sub-fund list or a register URL) and need the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Fget-fund#inspect) |
| [`fca-register/get-individual`](../models/fca-register/get-individual.md) | You have an individual_id (from search_individuals, a firm's individuals or a register URL) and need the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Fget-individual#inspect) |
| [`fca-register/list-downloads`](../models/fca-register/list-downloads.md) | You want a whole register extract (investment firms, PSD/EMD agents, appointed representatives ...) rather than per-record calls. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Flist-downloads#inspect) |
| [`fca-register/list-register`](../models/fca-register/list-register.md) | You need the complete list of registered cryptoasset firms or of unregistered cryptoasset businesses the FCA warns about. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Flist-register#inspect) |
| [`fca-register/search-firms`](../models/fca-register/search-firms.md) | You know (part of) a firm's name or its FRN and need its status, sectors, permission categories or the `firm_id` that get_firm takes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Fsearch-firms#inspect) |
| [`fca-register/search-funds`](../models/fca-register/search-funds.md) | You know (part of) a fund or umbrella name or a PRN and need its status, structure or the `fund_id` that get_fund takes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Fsearch-funds#inspect) |
| [`fca-register/search-individuals`](../models/fca-register/search-individuals.md) | You know an individual's name (or IRN) and need their status, roles, the firms they are approved at or the `individual_id` that… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fca-register%2Fsearch-individuals#inspect) |

## Quick start

[Preview `fca-register/get-firm` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fca-register%2Fget-firm) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/get-firm", "firm_id": "001b000000MfF1EAAV"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
