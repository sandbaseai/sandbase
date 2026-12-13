# ClinicalTrials.gov Search API: pricing, parameters and code examples

`clinicaltrials/search` · data API · ClinicalTrials.gov · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover NCT numbers for a topic before calling study or study_dates; list trials by sponsor, status or location.

## Pricing

- **$0.01 per call** (USD)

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

Search the registry (GET /api/v2/studies). Filter by condition, intervention, sponsor, location, title, free-text Essie expression, overall status, distance from a coordinate or an advanced Essie filter. Returns one page of study summaries with raw date structs (date + ACTUAL/ESTIMATED type) and a page token for the next page. Repeat every query parameter with page_token to continue.

### When to use

Discover NCT numbers for a topic before calling study or study_dates; list trials by sponsor, status or location.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "api_url": "https://clinicaltrials.gov/api/v2/studies?query.cond=Breast%20Cancer&query.intr=Pembrolizumab&fields=NCTId,BriefTitle,OfficialTitle,Acronym,OverallStatus,Why...",
  "next_page_token": "ZVNj7o2Elu8o3lpwUd7_5bbumpOQJJxsY_Cl1Pg",
  "observed_at_ms": 1790705160120,
  "source_url": "https://clinicaltrials.gov/search?cond=Breast%20Cancer&intr=Pembrolizumab",
  "studies": [
    {
      "acronym": null,
      "brief_title": "Safety and Efficacy of p53 Gene Therapy Combined With Immune Checkpoint Inhibitors in Solid Tumors.",
      "completion_date": {
        "date": "2022-12-31",
        "type": "ESTIMATED"
      },
      "conditions": [
        "Solid Tumor"
      ],
      "countries": [
        "United States"
      ],
      "enrollment": {
        "count": 40,
        "type": "ESTIMATED"
      },
      "has_results": false,
      "interventions": [
        {
          "name": "Ad-p53",
          "type": "DRUG"
        }
      ],
      "last_update_post_date": {
        "date": "2020-06-09",
        "type": "ACTUAL"
      },
      "lead_sponsor": {
        "class": "INDUSTRY",
        "name": "MultiVir, Inc."
      },
      "nct_id": "NCT03544723",
      "official_title": "A Phase 2, Multi-Center, Open Label Study to Evaluate Adenoviral p53 (Ad-p53) in Combination With Immune Checkpoint Inhibitor Therapy in Patients With Recurr...",
      "overall_status": "UNKNOWN",
      "phases": [
        "PHASE2"
      ],
      "primary_completion_date": {
        "date": "2022-06-30",
        "type": "ESTIMATED"
      },
      "source_url": "https://clinicaltrials.gov/study/NCT03544723",
      "start_date": {
        "date": "2018-10-01",
        "type": "ACTUAL"
      },
      "study_first_post_date": {
        "date": "2018-06-04",
        "type": "ACTUAL"
      },
      "study_type": "INTERVENTIONAL",
      "why_stopped": null
    }
  ],
  "total_count": 339
}
```

### Notes

- Data comes from ClinicalTrials.gov through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/clinicaltrials/search.json`](../../../catalog/models/clinicaltrials/search.json) · Store page: https://www.sandbase.ai/model/clinicaltrials/search
