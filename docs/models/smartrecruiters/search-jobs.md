# SmartRecruiters Search Jobs API: pricing, parameters and code examples

`smartrecruiters/search-jobs` · data API · SmartRecruiters · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here for a keyword or cross-company search, or for a company's newest openings.

## Pricing

- **$0.01 per call** (USD)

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

The newest postings (up to 100) matching a keyword, a company and a workplace type across every employer, from the public job search on jobs.smartrecruiters.com, with the total match count, newest first. Unquoted words are matched loosely (any term, fuzzily, in title or description); wrap a role title in double quotes for an exact phrase match. SmartRecruiters search returns no further pages and no date filter; truncated says when more matched.

### When to use

Start here for a keyword or cross-company search, or for a company's newest openings. Quote the role title ("Data Engineer") when you want postings of that role rather than every posting mentioning one of the words; results are newest first, so filter released_at for a time window. For every opening of one company use list_company_jobs; for the full text use get_job.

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

### Notes

- Data comes from SmartRecruiters through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/smartrecruiters/search-jobs.json`](../../../catalog/models/smartrecruiters/search-jobs.json) · Store page: https://www.sandbase.ai/model/smartrecruiters/search-jobs
