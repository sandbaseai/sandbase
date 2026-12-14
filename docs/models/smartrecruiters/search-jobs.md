# SmartRecruiters Search Jobs API: pricing, parameters and code examples

`smartrecruiters/search-jobs` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here for a keyword or cross-company search, or for a company's newest openings.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "smartrecruiters/search-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('smartrecruiters/search-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("smartrecruiters/search-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "smartrecruiters/search-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/smartrecruiters/search-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Keywords matched against posting titles and content. Unquoted words match loosely: any one of them, fuzzily, anywhere in the posting ("Azure Data Engineer" also returns nuclear and plumbing engineers). Wrap words in…  |
| `company` | string |  | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern:…  |
| `location_type` | string |  | Workplace type filter.  |

## Details

Returns up to 100 of the newest job postings matching a search query, company identifier, or workplace type across all employers on SmartRecruiters. Postings are sorted newest first and include basic role metadata, location details, and direct URLs. All request parameters are optional, allowing broad cross-company queries or filtered searches.

### Use cases

- Monitor newly published job openings across multiple employers matching specific title phrases.
- Track the latest roles posted by a specific company by filtering on its identifier.
- Find newly published remote job opportunities across the platform.
- Sample recent market hiring activity and track total matching job counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/smartrecruiters/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | No | SmartRecruiters company identifier: the first path segment of jobs.smartrecruiters.com/<company> (e.g. ServiceNow, BoschGroup). find_companies resolves a name to it. Matched case-insensitively upstream. Pattern: ^[A-Za-z0-9][A-Za-z0-9._-]{0,99}$. |
| `location_type` | string | No | Workplace type filter. |
| `query` | string | No | Keywords matched against posting titles and content. Unquoted words match loosely: any one of them, fuzzily, anywhere in the posting ("Azure Data Engineer" also returns nuclear and plumbing engineers). Wrap words in double quotes for an exact phrase match ("Data Engineer" returns only postings with that phrase); typographic quotes are accepted and straightened. There is no AND operator. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": null,
  "count": 100,
  "items": [
    {
      "company": {
        "identifier": "HeTongHuiSheYUMJAM",
        "logo_url": "https://www.smartrecruiters.com/backoffice/static/images/company/1x1.png",
        "name": "合同会社YUM JAM"
      },
      "id": "744000166821019",
      "location": {
        "city": "葛飾区",
        "country": "JP",
        "hybrid": true,
        "label": "葛飾区, Japan",
        "region": "東京都",
        "remote": false
      },
      "released_at": "2026-12-13T08:11:44.412Z",
      "title": "駐禁リスクなし！Amazon委託配送の軽貨物宅配ドライバー/最大報酬30,050円〜！メディア多数出演の話題の会社！",
      "url": "https://jobs.smartrecruiters.com/HeTongHuiSheYUMJAM/744000166821019--amazon-30-050-"
    }
  ],
  "location_type": null,
  "observed_at_ms": 1797150613928,
  "query": null,
  "source": "smartrecruiters.com",
  "total_found": 344643,
  "truncated": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of job postings returned in the current response items array, up to 100. |
| `total_found` | Total number of job postings matching the query criteria across the platform. |
| `truncated` | Boolean indicating whether more postings matched the query than could be returned in the 100-item limit. |
| `observed_at_ms` | Timestamp in milliseconds since Unix epoch when the search was executed. |
| `items[].id` | Unique numeric string identifier for the job posting. |
| `items[].title` | Job title as published by the employer. |
| `items[].released_at` | Publication timestamp of the job posting in ISO 8601 UTC format. |
| `items[].url` | Direct public web link to the job posting on jobs.smartrecruiters.com. |
| `items[].company.identifier` | The company slug used in SmartRecruiters URLs. |
| `items[].location.label` | Formatted human-readable location string, including city, region, or country. |

### Notes

- Unquoted search words match loosely against posting titles and descriptions; enclose multi-word roles in double quotes (e.g., "Data Engineer") for exact phrase matching.
- The endpoint does not support pagination beyond the first 100 newest results; check `truncated` to determine if additional matches exist.
- To resolve a company name into a valid identifier, use [smartrecruiters/find-companies](/apis/smartrecruiters/find-companies).
- For the complete opening history of a single employer, use [smartrecruiters/list-company-jobs](/apis/smartrecruiters/list-company-jobs), or retrieve full job descriptions via [smartrecruiters/get-job](/apis/smartrecruiters/get-job).
- Data comes from SmartRecruiters and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/search-jobs.json`](../../../catalog/models/smartrecruiters/search-jobs.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/search-jobs
