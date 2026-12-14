# SuccessFactors Jobs Search Jobs API: pricing, parameters and code examples

`successfactors/search-jobs` · data API · SAP SuccessFactors · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here with any career-site URL running on SAP SuccessFactors / jobs2web (rmkcdn.successfactors.com assets, /job/{slug}/{id}/ posting URLs).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "successfactors/search-jobs", "career_site": "https://jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('successfactors/search-jobs', {'career_site': 'https://jobs'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("successfactors/search-jobs", {
  "career_site": "https://jobs"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "successfactors/search-jobs", sandbase.Params{
	"career_site": "https://jobs",
})
```

Same call via the path form: `POST /v1/api/successfactors/search-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Keyword search (the site's q). Omit to list everything; when omitted a pasted URL's q applies.  |
| `locale` | string |  | Site language as the platform names it, e.g. de_DE or en_US; defaults to the site's default. Pattern: ^[a-z]{2,3}_[A-Z]{2}$.  |
| `offset` | number |  | Result offset (the site's startrow): 0 for the first page, then the previous page's next_offset.  |
| `filters` | array |  | Facet filters, ANDed: each {field, value} uses a `field` from a previous search_jobs `facets`. Values are what the site stores, not the label shown: ISO 3166-1 alpha-2 codes for country (DE), language codes for lang…  |
| `location` | string |  | Free-text location search (the site's locationsearch), e.g. Berlin. When omitted a pasted URL's locationsearch applies.  |
| `career_site` | string | yes | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and…  |

## Details

Search one SuccessFactors career site's open postings through its own /search/ page: keyword, location text and the site's facet filters (country, city, custom fields as each site exposes them), the site's page of results (25 on most sites) with offset paging and the total. Rows carry title, job id, URL, location, posted date, department and facility when the site lists them, plus every listed field with its label. Sites whose search results render only in the browser (newer Career Site Builder widget) are searched through their sitemap instead (title null, URL words matched).

### When to use

Start here with any career-site URL running on SAP SuccessFactors / jobs2web (rmkcdn.successfactors.com assets, /job/{slug}/{id}/ posting URLs). Read `facets` for filterable fields, page with next_offset, then call get_job with a row's url (or career_site + job_id) for the full description.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/successfactors/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"career_site": "https://jobs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `career_site` | string | Yes | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and optionsFacetsDD_* parameters, or a posting URL are fine). |
| `filters` | array<string> | No | Facet filters, ANDed: each {field, value} uses a `field` from a previous search_jobs `facets`. Values are what the site stores, not the label shown: ISO 3166-1 alpha-2 codes for country (DE), language codes for lang (en, de), and the displayed text for other fields (exact match; a value the site doesn't know returns no results). When omitted, optionsFacetsDD_* parameters of a pasted search URL apply. Not available on sitemap-backed sites. |
| `locale` | string | No | Site language as the platform names it, e.g. de_DE or en_US; defaults to the site's default. Pattern: ^[a-z]{2,3}_[A-Z]{2}$. |
| `location` | string | No | Free-text location search (the site's locationsearch), e.g. Berlin. When omitted a pasted URL's locationsearch applies. |
| `offset` | number | No | Result offset (the site's startrow): 0 for the first page, then the previous page's next_offset. |
| `query` | string | No | Keyword search (the site's q). Omit to list everything; when omitted a pasted URL's q applies. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "applied_filters": [],
  "attribution": "Source: the named employer's SAP SuccessFactors career site",
  "career_site": {
    "host": "jobs.fraunhofer.de",
    "url": "https://jobs.fraunhofer.de/"
  },
  "count": 25,
  "facets": [
    {
      "field": "customfield1",
      "label": "Einstiegslevel",
      "parameter": "optionsFacetsDD_customfield1"
    }
  ],
  "jobs": [
    {
      "department": null,
      "facility": "IBP - Bauphysik",
      "fields": [
        {
          "key": "shifttype",
          "label": "Arbeitsort",
          "value": "Stuttgart"
        }
      ],
      "job_id": "1435740733",
      "last_modified": null,
      "location": "Stuttgart",
      "posted_text": null,
      "slug_text": "Stuttgart Studentische Hilfskräfte für den Bereich Hygrothermik 70569",
      "title": "Studentische Hilfskräfte für den Bereich Hygrothermik",
      "url": "https://jobs.fraunhofer.de/job/Stuttgart-Studentische-Hilfskr%C3%A4fte-f%C3%BCr-den-Bereich-Hygrothermik-70569/1435740733/"
    }
  ],
  "layout": "table",
  "locale": null,
  "location": "",
  "next_offset": 25,
  "observed_at_ms": 1791538986703,
  "offset": 0,
  "query": "",
  "source": "search_page",
  "total": 758
}
```

### Notes

- Data comes from SuccessFactors Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/successfactors/search-jobs.json`](../../../catalog/models/successfactors/search-jobs.json) · Store page: https://www.sandbase.ai/model/successfactors/search-jobs
