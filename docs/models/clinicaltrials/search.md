# ClinicalTrials.gov Search API: pricing, parameters and code examples

`clinicaltrials/search` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover NCT numbers for a topic before calling study or study_dates; list trials by sponsor, status or location.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "clinicaltrials/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('clinicaltrials/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("clinicaltrials/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "clinicaltrials/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/clinicaltrials/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `near` | object |  | Only studies with a site within the radius of the coordinate (filter.geo=distance(lat,lon,radius)).  |
| `sort` | string |  | Sort by a field piece with optional direction, e.g. "LastUpdatePostDate:desc", or "@relevance" (default when a query is given). Pattern: ^(@relevance\|[A-Za-z][A-Za-z0-9]*(:(asc\|desc))?)$.  |
| `term` | string |  | Other terms searched across the record (query.term). Accepts Essie expressions such as AREA[StartDate]RANGE[2025-01-01,MAX].  |
| `title` | string |  | Words in the brief or official title, or acronym (query.titles).  |
| `status` | array |  | Overall status filter (filter.overallStatus); any of the listed values matches.  |
| `sponsor` | string |  | Sponsor or collaborator name (query.spons), e.g. "Merck".  |
| `location` | string |  | Location terms: city, state, country or facility (query.locn), e.g. "Boston".  |
| `condition` | string |  | Condition or disease (query.cond), e.g. "Breast Cancer". Essie syntax allowed.  |
| `page_size` | number |  | Studies per page (the API accepts up to 1000; capped at 100 here).  |
| `page_token` | string |  | next_page_token from the previous page. return the same query parameters again. Pattern: ^[A-Za-z0-9_-]+$.  |
| `agg_filters` | string |  | Facet filters as the site encodes them (aggFilters), e.g. "phase:3,status:rec". Pattern: ^[a-zA-Z]+:[a-zA-Z0-9_ ]+(,[a-zA-Z]+:[a-zA-Z0-9_ ]+)*$.  |
| `intervention` | string |  | Intervention or treatment (query.intr), e.g. "Pembrolizumab".  |
| `advanced_filter` | string |  | Essie filter expression applied after the query (filter.advanced), e.g. AREA[StartDateType]ESTIMATED.  |

## Details

This endpoint searches the ClinicalTrials.gov registry and returns a paginated list of study summaries along with dates, sponsors, conditions, and trial statuses. It accepts filters for disease conditions, interventions, sponsors, locations, geographic coordinates, recruitment statuses, and advanced Essie query expressions. To fetch detailed protocol information for an individual result, use the returned identifier with [clinicaltrials/study](/apis/clinicaltrials/study).

### Use cases

- Retrieve active NCT identifiers for a specific medical condition such as breast cancer.
- Monitor clinical trials associated with a specific pharmaceutical sponsor or collaborator.
- Identify terminated or halted studies and extract the recorded reason for study cessation.
- Locate geographically relevant trials using coordinate-based distance filters and city or country names.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/clinicaltrials/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advanced_filter` | string | No | Essie filter expression applied after the query (filter.advanced), e.g. AREA[StartDateType]ESTIMATED. |
| `agg_filters` | string | No | Facet filters as the site encodes them (aggFilters), e.g. "phase:3,status:rec". Pattern: ^[a-zA-Z]+:[a-zA-Z0-9_ ]+(,[a-zA-Z]+:[a-zA-Z0-9_ ]+)*$. |
| `condition` | string | No | Condition or disease (query.cond), e.g. "Breast Cancer". Essie syntax allowed. |
| `intervention` | string | No | Intervention or treatment (query.intr), e.g. "Pembrolizumab". |
| `location` | string | No | Location terms: city, state, country or facility (query.locn), e.g. "Boston". |
| `near` | object | No | Only studies with a site within the radius of the coordinate (filter.geo=distance(lat,lon,radius)). |
| `page_size` | number | No | Studies per page (the API accepts up to 1000; capped at 100 here). |
| `page_token` | string | No | next_page_token from the previous page. return the same query parameters again. Pattern: ^[A-Za-z0-9_-]+$. |
| `sort` | string | No | Sort by a field piece with optional direction, e.g. "LastUpdatePostDate:desc", or "@relevance" (default when a query is given). Pattern: ^(@relevance/[A-Za-z][A-Za-z0-9]*(:(asc/desc))?)$. |
| `sponsor` | string | No | Sponsor or collaborator name (query.spons), e.g. "Merck". |
| `status` | array<string> | No | Overall status filter (filter.overallStatus); any of the listed values matches. |
| `term` | string | No | Other terms searched across the record (query.term). Accepts Essie expressions such as AREA[StartDate]RANGE[2025-01-01,MAX]. |
| `title` | string | No | Words in the brief or official title, or acronym (query.titles). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/studies?fields=NCTId,BriefTitle,OfficialTitle,Acronym,OverallStatus,WhyStopped,StudyType,Phase,Condition,InterventionName,I...",
  "next_page_token": "ZVNj7o2Elu8o3lp9Vc2uuLb-mo6Qe5JsYP0",
  "observed_at_ms": 1797167769732,
  "source_url": "https://clinicaltrials.gov/search",
  "studies": [
    {
      "acronym": null,
      "brief_title": "The Study on Optimal Treatment and Clinical Outcome of Chronic Hepatitis B Patients With Inactive Hypoviremia",
      "completion_date": {
        "date": "2024-12",
        "type": "ESTIMATED"
      },
      "conditions": [
        "Chronic Hepatitis B"
      ],
      "countries": [
        "China"
      ],
      "enrollment": {
        "count": 1200,
        "type": "ESTIMATED"
      },
      "has_results": false,
      "interventions": [
        {
          "name": "PEG-IFN",
          "type": "DRUG"
        }
      ],
      "last_update_post_date": {
        "date": "2022-05-12",
        "type": "ACTUAL"
      },
      "lead_sponsor": {
        "class": "OTHER",
        "name": "Beijing Ditan Hospital"
      },
      "nct_id": "NCT05357235",
      "official_title": "The Clinical Outcome of Inactive HBsAg Carrier Patients With Low HBV DNA Levels and Normal ALT by Antiviral Therapy",
      "overall_status": "UNKNOWN",
      "phases": [],
      "primary_completion_date": {
        "date": "2024-12",
        "type": "ESTIMATED"
      },
      "source_url": "https://clinicaltrials.gov/study/NCT05357235",
      "start_date": {
        "date": "2022-01-01",
        "type": "ACTUAL"
      },
      "study_first_post_date": {
        "date": "2022-05-02",
        "type": "ACTUAL"
      },
      "study_type": "OBSERVATIONAL",
      "why_stopped": null
    }
  ],
  "total_count": 615845
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | An alphanumeric token used to request the subsequent page of search results. |
| `total_count` | The total number of studies matching the provided search criteria. |
| `studies[].nct_id` | The unique ClinicalTrials.gov identifier assigned to the trial, beginning with 'NCT'. |
| `studies[].brief_title` | The short public title of the clinical study. |
| `studies[].overall_status` | The current recruitment or execution status of the trial, such as COMPLETED, TERMINATED, or UNKNOWN. |
| `studies[].lead_sponsor.name` | The name of the primary organization or individual responsible for conducting the study. |
| `studies[].conditions[]` | The disease or health condition targeted by the trial. |
| `studies[].interventions[].name` | The specific drug, device, procedure, or intervention evaluated in the study. |
| `studies[].start_date.date` | The trial start date represented in YYYY-MM or YYYY-MM-DD format. |
| `studies[].why_stopped` | The reason reported by the sponsor if the study was halted or terminated early, or null if ongoing or completed. |

### Notes

- Pagination requires passing `page_token` with the exact value from `next_page_token` while repeating all other original query parameters.
- Page sizes can be configured up to a maximum limit of 100 studies per request.
- Dates are returned as structured objects containing a `date` string in YYYY-MM or YYYY-MM-DD format and a `type` string indicating whether the date is ACTUAL or ESTIMATED.
- For specialized date timelines and history of a specific record, pass the trial ID to [clinicaltrials/study-dates](/apis/clinicaltrials/study-dates).
- Data comes from ClinicalTrials.gov and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/search.json`](../../../catalog/models/clinicaltrials/search.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/search
