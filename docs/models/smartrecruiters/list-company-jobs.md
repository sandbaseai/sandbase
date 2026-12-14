# SmartRecruiters List Company Jobs API: pricing, parameters and code examples

`smartrecruiters/list-company-jobs` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To enumerate a company's openings, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/list-company-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('smartrecruiters/list-company-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("smartrecruiters/list-company-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "smartrecruiters/list-company-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/smartrecruiters/list-company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted company URL: careers.smartrecruiters.com/<company>[/<brand page>], jobs.smartrecruiters.com/<company>, or api.smartrecruiters.com/v1/companies/<company>/postings (parsed only; the API host is never contacted).…  |
| `query` | string |  | Keywords, as typed into the career site's search box.  |
| `cursor` | string |  | next_cursor from the previous call; omit to start. Pattern: ^[0-9]{1,5}(\.[0-9]{1,5}\.[0-9]{1,5})?$.  |
| `company` | string |  | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern:…  |
| `location` | string |  | Case-insensitive text matched against each posting's location (city, region, country, or the career-site group heading), e.g. Bangalore.  |

## Details

Every posting of one SmartRecruiters company, with keyword and location filters. A company whose openings all fit in SmartRecruiters search (100 or fewer) comes back in one call with posting dates and structured locations; larger ones are walked through the company's career site group by group (groups are usually locations), up to 8 site pages per call, with a resumable cursor until next_cursor is null.

### When to use

To enumerate a company's openings, e.g. from a pasted careers.smartrecruiters.com/<company> or api.smartrecruiters.com/v1/companies/<company>/postings URL. Pass next_cursor back as cursor until it is null; use get_job for a posting's full text and salary.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/list-company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | No | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern: ^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$. |
| `cursor` | string | No | next_cursor from the previous call; omit to start. Pattern: ^[0-9]{1,5}(\.[0-9]{1,5}\.[0-9]{1,5})?$. |
| `location` | string | No | Case-insensitive text matched against each posting's location (city, region, country, or the career-site group heading), e.g. Bangalore. |
| `query` | string | No | Keywords, as typed into the career site's search box. |
| `url` | string | No | A pasted company URL: careers.smartrecruiters.com/<company>[/<brand page>], jobs.smartrecruiters.com/<company>, or api.smartrecruiters.com/v1/companies/<company>/postings (parsed only; the API host is never contacted). Exactly one of company or url. Pattern: ^https?://((jobs/careers/www/api)\.)?smartrecruiters\.com/[A-Za-z0-9]. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "careers_url": "https://jobs.smartrecruiters.com/ServiceNow",
  "company": "ServiceNow",
  "count": 128,
  "cursor": null,
  "items": [
    {
      "employment_type": null,
      "group": "Addison, Texas",
      "group_size": 6,
      "id": "744000156841854",
      "location": {
        "city": null,
        "country": null,
        "hybrid": null,
        "label": "Addison, Texas",
        "region": null,
        "remote": null
      },
      "reference": "JB0076403",
      "released_at": null,
      "tags": [],
      "title": "Director, Regional Product Management",
      "url": "https://jobs.smartrecruiters.com/ServiceNow/744000156841854-director-regional-product-management"
    }
  ],
  "listing": "career_site",
  "location": null,
  "next_cursor": "5",
  "observed_at_ms": 1792696298457,
  "query": null,
  "source": "smartrecruiters.com",
  "total_found": 700
}
```

### Notes

- Data comes from SmartRecruiters and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/list-company-jobs.json`](../../../catalog/models/smartrecruiters/list-company-jobs.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/list-company-jobs
