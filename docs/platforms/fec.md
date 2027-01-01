# FEC API: 7 endpoints with pricing and code examples

Call 7 FEC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fec/candidates`](../models/fec/candidates.md) | Find a federal candidate's FEC candidate ID and principal campaign committee before asking for totals, filings or independent expenditures. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Fcandidates#inspect) |
| [`fec/committee-totals`](../models/fec/committee-totals.md) | How much a campaign, PAC or party committee raised, spent and has on hand in a cycle. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Fcommittee-totals#inspect) |
| [`fec/committees`](../models/fec/committees.md) | Resolve a campaign, PAC or party committee to its FEC committee ID, or list the committees linked to a candidate. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Fcommittees#inspect) |
| [`fec/disbursements`](../models/fec/disbursements.md) | See what a campaign, PAC or party committee spent money on, or which committees paid a vendor or another committee. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Fdisbursements#inspect) |
| [`fec/filings`](../models/fec/filings.md) | List a committee's or candidate's FEC filings, find the latest quarterly report, or get links to the filed documents. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Ffilings#inspect) |
| [`fec/independent-expenditures`](../models/fec/independent-expenditures.md) | Who spent independently for or against a candidate and how much, or what a super PAC spent on which races. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Findependent-expenditures#inspect) |
| [`fec/receipt-aggregates`](../models/fec/receipt-aggregates.md) | Where a committee's individual money comes from: small versus large donors, top states or top employers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fec%2Freceipt-aggregates#inspect) |

## Quick start

[Preview `fec/candidates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fec%2Fcandidates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/candidates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
