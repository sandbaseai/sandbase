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

This API retrieves full study records from ClinicalTrials.gov by study identifier or webpage URL. It returns structured trial protocol information, derived mesh terms, and top-level milestone dates. Requests require either an NCT identifier or a study URL, with options to filter returned sections or append posted study results.

### Use cases

- Extract eligibility criteria and study arm interventions for clinical trial patient-matching algorithms.
- Map trial site coordinates and institutional affiliations to analyze geographic study distribution.
- Track regulatory submission timelines, DMC oversight, and completion dates for competitive pipeline intelligence.
- Retrieve full study protocols and outcome measures from a previously obtained NCT ID discovered via [clinicaltrials/search](/apis/clinicaltrials/search).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/study" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nct_id": "NCT05159778"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/studies/NCT05159778?fields=ProtocolSection,DerivedSection,DocumentSection,AnnotationSection,HasResults",
  "brief_title": "Phase 2 Study of Imprime PGG and Pembrolizumab in Patients With HR+/HER2- Metastatic Breast Cancer (mBCA)",
  "completion_date": {
    "date": "2023-04-12",
    "type": "ACTUAL"
  },
  "has_results": false,
  "nct_id": "NCT05159778",
  "observed_at_ms": 1797263018371,
  "overall_status": "COMPLETED",
  "primary_completion_date": {
    "date": "2023-03-22",
    "type": "ACTUAL"
  },
  "record": {
    "derivedSection": {
      "conditionBrowseModule": {
        "ancestors": [
          {
            "id": "D009371",
            "term": "Neoplasms by Site"
          }
        ],
        "meshes": [
          {
            "id": "D001943",
            "term": "Breast Neoplasms"
          }
        ]
      },
      "interventionBrowseModule": {
        "meshes": [
          {
            "id": "C000612648",
            "term": "BTH1677"
          }
        ]
      },
      "miscInfoModule": {
        "submissionTracking": {
          "estimatedResultsFirstSubmitDate": "2024-04-02",
          "submissionInfos": [
            {
              "mcpReleaseN": 9,
              "releaseDate": "2024-04-02",
              "resetDate": "2024-04-29"
            }
          ]
        },
        "versionHolder": "2026-12-14"
      }
    },
    "hasResults": false,
    "protocolSection": {
      "armsInterventionsModule": {
        "armGroups": [
          {
            "interventionNames": [
              "Biological: Imprime PGG"
            ],
            "label": "Experimental",
            "type": "EXPERIMENTAL"
          }
        ],
        "interventions": [
          {
            "armGroupLabels": [
              "Experimental"
            ],
            "description": "Imprime PGG is a soluble, β-1,3/1,6 glucan isolated from the cell wall of a proprietary Saccharomyces cerevisiae yeast strain. Imprime PGG acts as a Pathogen...",
            "name": "Imprime PGG",
            "otherNames": [
              "Imprime"
            ],
            "type": "BIOLOGICAL"
          }
        ]
      },
      "conditionsModule": {
        "conditions": [
          "Malignant Neoplasm of Breast"
        ],
        "keywords": [
          "ER/PR+/ HER2(-) metastatic breast cancer"
        ]
      },
      "contactsLocationsModule": {
        "locations": [
          {
            "city": "Tucson",
            "country": "United States",
            "facility": "The University of Arizona Cancer Center - North Campus",
            "geoPoint": {
              "lat": 32.22174,
              "lon": -110.92648
            },
            "state": "Arizona",
            "zip": "10032"
          }
        ],
        "overallOfficials": [
          {
            "affiliation": "Stony Brook University",
            "name": "Alison Stopeck, MD",
            "role": "STUDY_CHAIR"
          }
        ]
      },
      "descriptionModule": {
        "briefSummary": "The primary objective of this Phase 2 Simon 2-Stage study is to determinate the Overall Response Rate (ORR) per RECIST v1.1 following treatment with Imprime ...",
        "detailedDescription": "Study PGG-BCA-2121 is a multicenter, open-label, Phase 2 study of patients with metastatic breast cancer who have progressed through prior hormonal therapy w..."
      },
      "designModule": {
        "designInfo": {
          "allocation": "NA",
          "interventionModel": "SINGLE_GROUP",
          "interventionModelDescription": "Open label Simon 2 stage design.",
          "maskingInfo": {
            "masking": "NONE"
          },
          "primaryPurpose": "TREATMENT"
        },
        "enrollmentInfo": {
          "count": 26,
          "type": "ACTUAL"
        },
        "phases": [
          "PHASE2"
        ],
        "studyType": "INTERVENTIONAL"
      },
      "eligibilityModule": {
        "eligibilityCriteria": "Inclusion Criteria:\n\n1. The patient (or legally acceptable representative if applicable) provides written informed consent for the trial.\n2. Be 18 years of a...",
        "healthyVolunteers": false,
        "minimumAge": "18 Years",
        "sex": "ALL",
        "stdAges": [
          "ADULT"
        ]
      },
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
      "ipdSharingStatementModule": {
        "ipdSharing": "NO"
      },
      "outcomesModule": {
        "primaryOutcomes": [
          {
            "description": "ORR by RECIST v1.1 following treatment with Imprime PGG + pembrolizumab",
            "measure": "Overall response rate (ORR)",
            "timeFrame": "Within 24 months of last patient enrolled"
          }
        ],
        "secondaryOutcomes": [
          {
            "description": "PFS by RECIST v1.1 following treatment with Imprime PGG + pembrolizumab",
            "measure": "Median Progression Free Survival (mPFS)",
            "timeFrame": "Within 24 months of last patient enrolled"
          }
        ]
      },
      "oversightModule": {
        "isFdaRegulatedDevice": false,
        "isFdaRegulatedDrug": true,
        "isUsExport": true,
        "oversightHasDmc": true
      },
      "sponsorCollaboratorsModule": {
        "collaborators": [
          {
            "class": "INDUSTRY",
            "name": "Merck Sharp & Dohme LLC"
          }
        ],
        "leadSponsor": {
          "class": "INDUSTRY",
          "name": "HiberCell, Inc."
        },
        "responsibleParty": {
          "type": "SPONSOR"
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

### Response fields

| Field | Meaning |
|---|---|
| `nct_id` | The unique 11-character ClinicalTrials.gov registry identifier matching the pattern NCT followed by eight digits. |
| `overall_status` | The current recruitment or operational status of the study, such as COMPLETED or RECRUITING. |
| `completion_date.date` | The final study completion date formatted as an ISO 8601 calendar date (YYYY-MM-DD). |
| `completion_date.type` | Indicates whether the completion date is an ESTIMATED target or an ACTUAL verified date. |
| `record.protocolSection.designModule.enrollmentInfo.count` | The target or verified total participant enrollment count for the study. |
| `record.protocolSection.contactsLocationsModule.locations[].geoPoint.lat` | The latitude coordinate of a study facility location expressed as a decimal number. |
| `record.protocolSection.contactsLocationsModule.locations[].geoPoint.lon` | The longitude coordinate of a study facility location expressed as a decimal number. |
| `record.protocolSection.eligibilityModule.eligibilityCriteria` | The complete unformatted text block detailing participant inclusion and exclusion criteria. |
| `record.protocolSection.outcomesModule.primaryOutcomes[].measure` | The specific metric, scale, or endpoint assessment defined as a primary trial outcome. |
| `has_results` | A boolean indicating whether clinical study results have been submitted and posted to the registry. |

### Notes

- The parameters `nct_id` (pattern `^[Nn][Cc][Tt][0-9]{8}$`) and `url` (pattern `^https?://`) are mutually exclusive; exactly one must be provided.
- By default, `resultsSection` data is excluded to minimize payload size; set `include_results` to true or include `ResultsSection` in `fields` to retrieve posted trial outcomes.
- Use the `fields` array to request specific modules (such as `StatusModule` or `EligibilityModule`) to reduce response latency and payload weight.
- To look up valid section and module names for the `fields` filter, use [clinicaltrials/field-values](/apis/clinicaltrials/field-values).
- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/study.json`](../../../catalog/models/clinicaltrials/study.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/study
