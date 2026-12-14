# FEC API: 7 endpoints with pricing and code examples

Call 7 FEC endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`fec/candidates`](../models/fec/candidates.md) | Find a federal candidate's FEC candidate ID and principal campaign committee before asking for totals, filings or independent expenditures. | about $0.01 per call |
| [`fec/committee-totals`](../models/fec/committee-totals.md) | How much a campaign, PAC or party committee raised, spent and has on hand in a cycle. | about $0.01 per call |
| [`fec/committees`](../models/fec/committees.md) | Resolve a campaign, PAC or party committee to its FEC committee ID, or list the committees linked to a candidate. | about $0.01 per call |
| [`fec/disbursements`](../models/fec/disbursements.md) | See what a campaign, PAC or party committee spent money on, or which committees paid a vendor or another committee. | about $0.01 per call |
| [`fec/filings`](../models/fec/filings.md) | List a committee's or candidate's FEC filings, find the latest quarterly report, or get links to the filed documents. | about $0.01 per call |
| [`fec/independent-expenditures`](../models/fec/independent-expenditures.md) | Who spent independently for or against a candidate and how much, or what a super PAC spent on which races. | about $0.01 per call |
| [`fec/receipt-aggregates`](../models/fec/receipt-aggregates.md) | Where a committee's individual money comes from: small versus large donors, top states or top employers. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/candidates"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
