# FEC Disbursements API: pricing, parameters and code examples

`fec/disbursements` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

See what a campaign, PAC or party committee spent money on, or which committees paid a vendor or another committee.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/disbursements"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/disbursements', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fec/disbursements", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fec/disbursements", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fec/disbursements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort.  |
| `cursor` | string |  | next_cursor from the previous call. Keep the same filters and sort. Pattern: ^last_index=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){0,5}$\|^[a-z_]+=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){1,5}$.  |
| `max_date` | string |  | Latest disbursement date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `min_date` | string |  | Earliest disbursement date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `max_amount` | number |  | Maximum amount in dollars.  |
| `min_amount` | number |  | Minimum amount in dollars.  |
| `committee_id` | string |  | Spending committee, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$.  |
| `recipient_name` | string |  | Recipient name search, e.g. a vendor. Pattern: \S.  |
| `recipient_state` | string |  | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$.  |
| `purpose_category` | string |  | FEC disbursement purpose category.  |
| `recipient_committee_id` | string |  | Committee that received the payment. Pattern: ^[Cc][0-9]{8}$.  |
| `two_year_transaction_period` | number |  | Transaction period; FEC defaults to the current one, named by its even year: 2024 covers 2023-2024.  |

## Details

Itemized disbursements (FEC Schedule B): who a committee paid, how much, when and for what (purpose, category, report line), newest first or by amount. Filter by spending committee, recipient name or committee, recipient state, purpose category, transaction period, date and amount ranges. Contribution refunds to individuals (lines 20a/28a) are withheld because they name individual contributors.

### When to use

See what a campaign, PAC or party committee spent money on, or which committees paid a vendor or another committee.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/disbursements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `committee_id` | string | No | Spending committee, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$. |
| `cursor` | string | No | next_cursor from the previous call. Keep the same filters and sort. Pattern: ^last_index=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){0,5}$/^[a-z_]+=[A-Za-z0-9.:_-]{1,40}(&[a-z_]+=[A-Za-z0-9.:_-]{1,40}){1,5}$. |
| `max_amount` | number | No | Maximum amount in dollars. |
| `max_date` | string | No | Latest disbursement date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `min_amount` | number | No | Minimum amount in dollars. |
| `min_date` | string | No | Earliest disbursement date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `purpose_category` | string | No | FEC disbursement purpose category. |
| `recipient_committee_id` | string | No | Committee that received the payment. Pattern: ^[Cc][0-9]{8}$. |
| `recipient_name` | string | No | Recipient name search, e.g. a vendor. Pattern: \S. |
| `recipient_state` | string | No | Two-letter US state or territory code, e.g. MA. Pattern: ^[A-Za-z]{2}$. |
| `sort` | string | No | Sort. |
| `two_year_transaction_period` | number | No | Transaction period; FEC defaults to the current one, named by its even year: 2024 covers 2023-2024. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_cursor": "last_index=4080320261540961509&last_disbursement_date=2026-06-26",
  "observed_at_ms": 1797128239847,
  "per_page": 10,
  "records": [
    {
      "amendment_indicator": "A",
      "amendment_indicator_desc": "ADD",
      "back_reference_schedule_id": null,
      "back_reference_transaction_id": null,
      "beneficiary_committee_name": null,
      "candidate_first_name": null,
      "candidate_id": null,
      "candidate_last_name": null,
      "candidate_middle_name": null,
      "candidate_name": null,
      "candidate_office": null,
      "candidate_office_description": null,
      "candidate_office_district": null,
      "candidate_office_state": null,
      "candidate_office_state_full": null,
      "candidate_prefix": null,
      "candidate_suffix": null,
      "category_code": null,
      "category_code_full": null,
      "comm_dt": null,
      "committee_id": "C00500843",
      "committee_name": "WARREN FOR SENATE, INC.",
      "conduit_committee_city": null,
      "conduit_committee_name": null,
      "conduit_committee_state": null,
      "conduit_committee_street1": null,
      "conduit_committee_street2": null,
      "conduit_committee_zip": null,
      "disbursement_amount": 2.25,
      "disbursement_date": "2026-06-30",
      "disbursement_description": "CREDIT CARD PROCESSING FEES",
      "disbursement_purpose_category": "OTHER",
      "disbursement_type": null,
      "disbursement_type_description": null,
      "election_type": "P2030",
      "election_type_full": null,
      "entity_type": "ORG",
      "entity_type_desc": "ORGANIZATION",
      "fec_election_type_desc": "PRIMARY",
      "fec_election_year": "2030",
      "file_number": 1994840,
      "filing_form": "F3",
      "image_number": "202607159875367057",
      "line_number": "17",
      "line_number_label": "Operating Expenditures",
      "link_id": 4071520261534060500,
      "load_date": "2026-08-04T02:51:28",
      "memo_code": null,
      "memo_code_full": null,
      "memo_text": null,
      "memoed_subtotal": false,
      "national_committee_nonfederal_account": null,
      "original_sub_id": null,
      "payee_employer": null,
      "payee_first_name": null,
      "payee_last_name": null,
      "payee_middle_name": null,
      "payee_occupation": null,
      "payee_prefix": null,
      "payee_suffix": null,
      "pdf_url": "https://docquery.fec.gov/cgi-bin/fecimg/?202607159875367057",
      "recipient_city": "SAN FRANCISCO",
      "recipient_committee_id": null,
      "recipient_name": "SHOPIFY",
      "recipient_state": "CA",
      "recipient_zip": "941054537",
      "ref_disp_excess_flg": null,
      "report_type": "Q2",
      "report_year": "2026",
      "schedule_type": "SB",
      "schedule_type_full": "ITEMIZED DISBURSEMENTS",
      "semi_annual_bundled_refund": "0.00",
      "spender_committee_designation": "P",
      "spender_committee_org_type": null,
      "spender_committee_type": "S",
      "sub_id": "4080320261540961422",
      "transaction_id": "500140104",
      "two_year_transaction_period": 2026,
      "unused_recipient_committee_id": null
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/schedules/schedule_b/?committee_id=C00500843&sort=-disbursement_date&per_page=10",
  "total_count": 38275,
  "withheld_individual_refunds": 0
}
```

### Notes

- Data comes from FEC through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/disbursements.json`](../../../catalog/models/fec/disbursements.json) · Store page: https://www.sandbase.ai/model/fec/disbursements
