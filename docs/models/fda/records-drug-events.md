# FDA Records Drug Events API: pricing, parameters and code examples

`fda/records-drug-events` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

FAERS drug adverse event reports: patient reactions, suspect and concomitant drugs, seriousness and reporter qualification.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-events', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-events", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-events", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-drug-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

This API provides access to FDA Adverse Event Reporting System (FAERS) records, covering post-marketing reports of adverse drug reactions, patient demographics, and therapeutic indications. Users can query by specific fields such as drug names, reaction terms, and date ranges, or retrieve a specific report directly using its unique source identifier.

### Use cases

- Track reported adverse reactions and side effects associated with specific medicinal products.
- Analyze patient demographic trends such as age and sex in reported drug reactions.
- Identify seriousness outcomes including hospitalizations or fatalities across distinct reporting periods.
- Cross-reference suspect drugs with standardized product identifiers like NDC and RxCUI.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `query` | string | No | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are preserved. Mutually exclusive with record_id. Omit both to browse source default order. |
| `record_id` | string | No | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "drug_events",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-10-28",
  "next_skip": 5,
  "observed_at_ms": 1797196918352,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "companynumb": "JACAN16471",
        "fulfillexpeditecriteria": "1",
        "patient": {
          "drug": [
            {
              "drugadministrationroute": "041",
              "drugauthorizationnumb": "019813",
              "drugcharacterization": "1",
              "drugindication": "DRUG ABUSE",
              "medicinalproduct": "DURAGESIC-100"
            }
          ],
          "patientdeath": {
            "patientdeathdate": null,
            "patientdeathdateformat": null
          },
          "patientonsetage": "26",
          "patientonsetageunit": "801",
          "patientsex": "1",
          "reaction": [
            {
              "reactionmeddrapt": "DRUG ADMINISTRATION ERROR"
            }
          ]
        },
        "primarysource": {
          "qualification": "3",
          "reportercountry": "CANADA"
        },
        "receiptdate": "20080625",
        "receiptdateformat": "102",
        "receivedate": "20080707",
        "receivedateformat": "102",
        "receiver": null,
        "safetyreportid": "5801206-7",
        "sender": {
          "senderorganization": "FDA-Public Use"
        },
        "serious": "1",
        "seriousnessdeath": "1",
        "transmissiondate": "20090109",
        "transmissiondateformat": "102"
      },
      "record_id": "5801206-7",
      "source_url": "https://api.fda.gov/drug/event.json?search=safetyreportid%3A%225801206-7%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/event.json?skip=0&limit=5",
  "total_matching": 21054159
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].record_id` | The unique identifier for the safety report within the dataset, matching the report's safetyreportid. |
| `records[].data.safetyreportid` | The FAERS identifier assigned to the individual adverse event case report. |
| `records[].data.receivedate` | The date the report was received by the FDA, formatted as YYYYMMDD. |
| `records[].data.serious` | An indicator code ('1' for true) designating whether the adverse event resulted in a serious clinical outcome. |
| `records[].data.patient.patientonsetage` | The age of the patient at the time the reaction began, represented as a numeric string. |
| `records[].data.patient.patientsex` | The coded sex of the patient, where '1' represents male and '2' represents female. |
| `records[].data.patient.drug[].medicinalproduct` | The reported commercial or generic brand name of the drug administered to the patient. |
| `records[].data.patient.drug[].openfda.package_ndc[]` | Standardized National Drug Code package identifiers associated with the reported product. |
| `records[].data.patient.reaction[].reactionmeddrapt` | The adverse event term mapped to the Medical Dictionary for Regulatory Activities (MedDRA) Preferred Term. |
| `records[].data.primarysource.qualification` | A coded identifier designating the occupation or qualification of the person reporting the event. |

### Notes

- The query and record_id parameters are mutually exclusive; omitting both returns records in default order.
- Search expressions in query must not be URL-encoded and must use explicit spaces around operators such as AND, OR, and TO (e.g., receivedate:[20250101 TO 20251231]).
- Pagination is handled via limit and skip parameters, with next_skip indicating the offset for subsequent pages.
- To review manufacturer details and packaging data for reported medications, cross-reference records with [fda/records-drug-ndc](/apis/fda/records-drug-ndc) or [fda/records-drug-labels](/apis/fda/records-drug-labels).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-events.json`](../../../catalog/models/fda/records-drug-events.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-events
