# SEC EDGAR Ownership 13D13G Get API: pricing, parameters and code examples

`sec-edgar/ownership-13d13g-get` · data API · SEC EDGAR · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To read one filing's reporting persons and ownership figures when its accession is known.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sec-edgar/ownership-13d13g-get", "accession": "0000059478-26-000095"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-get', {'accession': '0000059478-26-000095'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-get", {
  "accession": "0000059478-26-000095"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/ownership-13d13g-get", sandbase.Params{
	"accession": "0000059478-26-000095",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | A filer's or the subject company's CIK. Default: the accession's first ten digits, which is the filer for self-filed schedules but a filing agent for others (pass cik then).  |
| `accession` | string | yes | EDGAR accession number with dashes (0000059478-26-000095). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

This endpoint retrieves ownership details and reporting entities from a single SEC Schedule 13D or 13G filing. It requires an EDGAR accession number and an optional filer or subject company CIK. For structured XML filings, the API parses reporting persons, share counts, and voting authority; legacy filings return submission metadata only.

### Use cases

- Extracting beneficial ownership percentages and share counts for a known Schedule 13D or 13G accession number.
- Auditing sole versus shared voting and dispositive power allocations across co-filers.
- Identifying the reporting entities, fund types, and CUSIPs associated with a major stake acquisition.
- Obtaining direct links to the raw submission text and parsed XML documents on EDGAR.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession": "0000059478-26-000095", "cik": "0000059478"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession` | string | Yes | EDGAR accession number with dashes (0000059478-26-000095). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | A filer's or the subject company's CIK. Default: the accession's first ten digits, which is the filer for self-filed schedules but a filing agent for others (pass cik then). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "located_by_cik": "0000059478",
  "observed_at_ms": 1797262185199,
  "publication_id": "aabeedd119ad0054255a384f7d7a0552dc74669773d061d5207175a5e95e352d",
  "record": {
    "accession": "0000059478-26-000095",
    "amendment": false,
    "complete_submission_url": "https://www.sec.gov/Archives/edgar/data/59478/0000059478-26-000095.txt",
    "cusips": [
      "89531N100"
    ],
    "event_date": "2026-10-13",
    "event_date_as_filed": "10/13/2026",
    "filer_cik": "0000059478",
    "filing_date": "2026-10-16",
    "filing_folder_url": "https://www.sec.gov/Archives/edgar/data/59478/000005947826000095/",
    "form_type": "SCHEDULE 13D",
    "index_entities": [
      {
        "cik": "0000059478",
        "name": "ELI LILLY & Co"
      }
    ],
    "issuer_cik": "0002139097",
    "issuer_name": "TRex Bio, Inc.",
    "primary_doc_url": "https://www.sec.gov/Archives/edgar/data/59478/000005947826000095/primary_doc.xml",
    "publication_id": "aabeedd119ad0054255a384f7d7a0552dc74669773d061d5207175a5e95e352d",
    "reporting_person_count": 1,
    "reporting_persons": [
      {
        "aggregate_amount_owned": 5480872,
        "cik": "0000059478",
        "citizenship_or_organization": "IN",
        "comment": "This percentage is calculated based upon 27,577,535 outstanding shares of common stock of the Issuer (\"Common Stock\") outstanding on October 13, 2026, after ...",
        "fund_type": "WC",
        "member_group": null,
        "name": "ELI LILLY & Co",
        "percent_of_class": 19.9,
        "shared_dispositive_power": 0,
        "shared_voting_power": 0,
        "sole_dispositive_power": 5480872,
        "sole_voting_power": 5480872,
        "type_of_reporting_person": "CO"
      }
    ],
    "retrieved_at": "2026-12-14T15:29:45Z",
    "rules": [],
    "schedule": "13D",
    "schema_version": "X0202",
    "security_class_title": "Common Stock, par value $0.0001 per share",
    "source_record_id": "0000059478-26-000095",
    "source_url": "https://www.sec.gov/Archives/edgar/data/59478/000005947826000095/primary_doc.xml",
    "structured": true,
    "structured_note": null,
    "submission_type": "SCHEDULE 13D"
  },
  "source_url": "https://data.sec.gov/submissions/CIK0000059478.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `record.accession` | The unique 20-character EDGAR accession number in `##########-##-######` format. |
| `record.event_date` | The date when the reporting threshold event occurred, formatted as YYYY-MM-DD. |
| `record.issuer_cik` | The ten-digit CIK identifier of the issuer whose securities are being reported. |
| `record.cusips[]` | List of 9-character CUSIP identifiers for the securities covered by the filing. |
| `record.structured` | True if the filing was parsed from a structured XML submission, or false if it is a legacy text-only form. |
| `record.reporting_persons[].name` | The legal name of the beneficial owner or reporting entity. |
| `record.reporting_persons[].aggregate_amount_owned` | Total number of shares or units beneficially owned by the reporting person. |
| `record.reporting_persons[].percent_of_class` | Percentage of the security class beneficially owned by the reporting person. |
| `record.reporting_persons[].sole_voting_power` | Number of shares over which the reporting person exercises sole voting control. |

### Notes

- The `accession` parameter must match the EDGAR accession regex pattern `^[0-9]{10}-[0-9]{2}-[0-9]{6}$`.
- If the schedule was submitted by a filing agent rather than self-filed, provide the filer or issuer CIK in `cik` to locate the record.
- Requests return `not_found` if the accession is not a Schedule 13D/13G or does not appear in the target CIK's submissions document.
- To locate accession numbers by date or entity, use [sec-edgar/ownership-13d13g-list](/apis/sec-edgar/ownership-13d13g-list).
- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-get.json`](../../../catalog/models/sec-edgar/ownership-13d13g-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-get
