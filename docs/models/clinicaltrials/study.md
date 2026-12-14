# ClinicalTrials.gov Study API: pricing, parameters and code examples

`clinicaltrials/study` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an NCT number (from search, a pasted clinicaltrials.gov/study URL or elsewhere) and need the full protocol, eligibility, locations, outcomes or posted results.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/study"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/study', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/study", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/study", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clinicaltrials/study` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A clinicaltrials.gov/study/NCT... or classic ct2/show/NCT... URL. Mutually exclusive with nct_id. Pattern: ^https?://.  |
| `fields` | array |  | Field pieces to return (names from /api/v2/studies/metadata, e.g. StatusModule, IdentificationModule, EligibilityModule, ResultsSection). Default: every section except results.  |
| `nct_id` | string |  | NCT number, e.g. NCT05159778. Mutually exclusive with url. Pattern: ^[Nn][Cc][Tt][0-9]{8}$.  |
| `include_results` | boolean |  | Include resultsSection (posted results; can be megabytes) when fields is not given.  |

## Details

One study record by NCT number (GET /api/v2/studies/{nctId}). Returns the raw registry record (protocolSection, derivedSection, documentSection, annotationSection; resultsSection only when include_results is true) plus the status dates lifted out. Use fields to request a subset of module or field pieces (e.g. ["StatusModule"]) and keep the response small.

### When to use

You have an NCT number (from search, a pasted clinicaltrials.gov/study URL or elsewhere) and need the full protocol, eligibility, locations, outcomes or posted results.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/study" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fields` | array<string> | No | Field pieces to return (names from /api/v2/studies/metadata, e.g. StatusModule, IdentificationModule, EligibilityModule, ResultsSection). Default: every section except results. |
| `include_results` | boolean | No | Include resultsSection (posted results; can be megabytes) when fields is not given. |
| `nct_id` | string | No | NCT number, e.g. NCT05159778. Mutually exclusive with url. Pattern: ^[Nn][Cc][Tt][0-9]{8}$. |
| `url` | string | No | A clinicaltrials.gov/study/NCT... or classic ct2/show/NCT... URL. Mutually exclusive with nct_id. Pattern: ^https?://. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/studies/NCT05159778?fields=IdentificationModule,StatusModule,HasResults,NCTId",
  "brief_title": "Phase 2 Study of Imprime PGG and Pembrolizumab in Patients With HR+/HER2- Metastatic Breast Cancer (mBCA)",
  "completion_date": {
    "date": "2023-04-12",
    "type": "ACTUAL"
  },
  "has_results": false,
  "nct_id": "NCT05159778",
  "observed_at_ms": 1790705145940,
  "overall_status": "COMPLETED",
  "primary_completion_date": {
    "date": "2023-03-22",
    "type": "ACTUAL"
  },
  "record": {
    "hasResults": false,
    "protocolSection": {
      "identificationModule": {
        "briefTitle": "Phase 2 Study of Imprime PGG and Pembrolizumab in Patients With HR+/HER2- Metastatic Breast Cancer (mBCA)",
        "nctId": "NCT05159778",
        "officialTitle": "A Multicenter, Open-label, Phase 2 Study of Imprime PGG and Pembrolizumab in Patients With Metastatic Breast Cancer (mBCA) Who Have Progressed Through Prior ...",
        "orgStudyIdInfo": {
          "id": "PGG-BCA2121 / MK-3475-C99"
        },
        "organization": {
          "class": "INDUSTRY",
          "fullName": "HiberCell, Inc."
        }
      },
      "statusModule": {
        "completionDateStruct": {
          "date": "2023-04-12",
          "type": "ACTUAL"
        },
        "expandedAccessInfo": {
          "hasExpandedAccess": false
        },
        "lastUpdatePostDateStruct": {
          "date": "2023-06-22",
          "type": "ACTUAL"
        },
        "lastUpdateSubmitDate": "2023-06-19",
        "overallStatus": "COMPLETED",
        "primaryCompletionDateStruct": {
          "date": "2023-03-22",
          "type": "ACTUAL"
        },
        "startDateStruct": {
          "date": "2021-11-09",
          "type": "ACTUAL"
        },
        "statusVerifiedDate": "2022-07",
        "studyFirstPostDateStruct": {
          "date": "2021-12-16",
          "type": "ACTUAL"
        },
        "studyFirstSubmitDate": "2021-11-10",
        "studyFirstSubmitQcDate": "2021-12-02"
      }
    }
  },
  "source_url": "https://clinicaltrials.gov/study/NCT05159778",
  "start_date": {
    "date": "2021-11-09",
    "type": "ACTUAL"
  }
}
```

### Notes

- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study.json`](../../../catalog/models/clinicaltrials/study.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study
