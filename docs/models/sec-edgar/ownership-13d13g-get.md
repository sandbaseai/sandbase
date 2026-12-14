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
  -d '{"model": "sec-edgar/ownership-13d13g-get", "accession": "0001437749-26-039419"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sec-edgar/ownership-13d13g-get', {'accession': '0001437749-26-039419'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sec-edgar/ownership-13d13g-get", {
  "accession": "0001437749-26-039419"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sec-edgar/ownership-13d13g-get", sandbase.Params{
	"accession": "0001437749-26-039419",
})
```

Same call via the path form: `POST /v1/api/sec-edgar/ownership-13d13g-get` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | A filer's or the subject company's CIK. Default: the accession's first ten digits, which is the filer for self-filed schedules but a filing agent for others (pass cik then).  |
| `accession` | string | yes | EDGAR accession number with dashes (0000059478-26-000095). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$.  |

## Details

One Schedule 13D/13G filing by accession number: located in the submissions document of a filer or the subject company (data.sec.gov), then its primary_doc.xml parsed when the form is a structured SCHEDULE 13D/13G[/A] (legacy SC 13D/13G filings return metadata only). An accession that is not a 13D/13G, or not among that CIK's filings, is not_found.

### When to use

To read one filing's reporting persons and ownership figures when its accession is known.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sec-edgar/ownership-13d13g-get" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"accession": "0001437749-26-039419", "cik": "320193"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `accession` | string | Yes | EDGAR accession number with dashes (0000059478-26-000095). Pattern: ^[0-9]{10}-[0-9]{2}-[0-9]{6}$. |
| `cik` | string | No | A filer's or the subject company's CIK. Default: the accession's first ten digits, which is the filer for self-filed schedules but a filing agent for others (pass cik then). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "located_by_cik": "0000059478",
  "observed_at_ms": 1792363615081,
  "publication_id": "9cfe1b2fcefe209f70224999dc353600987764a8ca8278d388fbc01232f4e0d3",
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
    "publication_id": "9cfe1b2fcefe209f70224999dc353600987764a8ca8278d388fbc01232f4e0d3",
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
    "retrieved_at": "2026-10-18T22:46:55Z",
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

### Notes

- Data comes from SEC EDGAR and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sec-edgar/ownership-13d13g-get.json`](../../../catalog/models/sec-edgar/ownership-13d13g-get.json) · Store page: https://www.sandbase.ai/model/sec-edgar/ownership-13d13g-get
