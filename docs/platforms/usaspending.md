# USAspending API: 7 endpoints with pricing and code examples

Call 7 USAspending endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`usaspending/agencies-agency`](../models/usaspending/agencies-agency.md) | Toptier agency overview for a fiscal year by CGAC/FREC code (097 Department of Defense, 075 Health and Human Services, 036 Veterans… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Fagencies-agency#inspect) |
| [`usaspending/awards-award`](../models/usaspending/awards-award.md) | One USAspending prime award by generated_unique_award_id (CONT_AWD_…, CONT_IDV_…, ASST_NON_…, ASST_AGG_…) or numeric internal id:… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Fawards-award#inspect) |
| [`usaspending/awards-award-search`](../models/usaspending/awards-award-search.md) | Search US federal contract awards and other USAspending prime awards (who won a federal contract, tender or RFP, for how much and from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Fawards-award-search#inspect) |
| [`usaspending/awards-idv-children`](../models/usaspending/awards-idv-children.md) | Awards issued under an indefinite delivery vehicle: child awards (orders), child IDVs or grandchild awards, newest period start first,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Fawards-idv-children#inspect) |
| [`usaspending/awards-subawards`](../models/usaspending/awards-subawards.md) | Subawards reported under one prime award (FSRS data), newest first: subaward number, sub-recipient name, amount, action date and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Fawards-subawards#inspect) |
| [`usaspending/awards-transactions`](../models/usaspending/awards-transactions.md) | Transactions (individual actions and modifications) of one award, newest action first: obligation per action (negative for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Fawards-transactions#inspect) |
| [`usaspending/recipients-recipient`](../models/usaspending/recipients-recipient.md) | Recipient profile by USAspending recipient_id (hash with -C/-P/-R level) or 12-character UEI: names, identifiers, parent, business types,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usaspending%2Frecipients-recipient#inspect) |

## Quick start

[Preview `usaspending/agencies-agency` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=usaspending%2Fagencies-agency) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usaspending/agencies-agency", "toptier_code": "097"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
