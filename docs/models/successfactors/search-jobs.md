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
  -d '{"model": "successfactors/search-jobs", "career_site": "https://jobs.fraunhofer.de/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('successfactors/search-jobs', {'career_site': 'https://jobs.fraunhofer.de/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("successfactors/search-jobs", {
  "career_site": "https://jobs.fraunhofer.de/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "successfactors/search-jobs", sandbase.Params{
	"career_site": "https://jobs.fraunhofer.de/",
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

This API searches open job postings hosted on an employer's SAP SuccessFactors career site. It accepts a career site URL alongside optional keyword, location, facet filter, locale, and pagination offset parameters. It returns matching job listings with metadata, available facet filters, and pagination offsets.

### Use cases

- Indexing all active job listings from an employer's SuccessFactors career site.
- Searching open roles by location and keyword to monitor hiring demand in specific regions.
- Discovering employer-specific facet filters such as entry levels or business departments.
- Collecting job IDs and listing URLs to feed into detailed job description extraction pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/successfactors/search-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"career_site": "https://jobs.fraunhofer.de/"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
      "facility": "IOSB - Optronik, Systemtechnik und Bildauswertung",
      "fields": [
        {
          "key": "shifttype",
          "label": "Arbeitsort",
          "value": "Ettlingen"
        }
      ],
      "job_id": "1439002733",
      "last_modified": null,
      "location": "Ettlingen",
      "posted_text": null,
      "slug_text": "Ettlingen Wissenschaftler im Bereich Festkörperlaser (all genders) 76275",
      "title": "Wissenschaftler im Bereich Festkörperlaser (all genders)",
      "url": "https://jobs.fraunhofer.de/job/Ettlingen-Wissenschaftler-im-Bereich-Festk%C3%B6rperlaser-%28all-genders%29-76275/1439002733/"
    }
  ],
  "layout": "table",
  "locale": null,
  "location": "",
  "next_offset": 25,
  "observed_at_ms": 1797262567336,
  "offset": 0,
  "query": "",
  "source": "search_page",
  "total": 724
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | The total number of open job postings matching the query criteria across the career site. |
| `next_offset` | The integer offset to pass in the next request to fetch the subsequent page of results. |
| `facets[].field` | The filter key name (such as customfield1) accepted by the filters request parameter. |
| `facets[].label` | The human-readable display label for the facet filter as shown on the career site. |
| `jobs[].job_id` | The unique numeric or alphanumeric identifier for the job posting on the platform. |
| `jobs[].title` | The job listing title displayed on the career portal, or null on sitemap-fallback sites. |
| `jobs[].url` | The full web URL pointing directly to the job posting. |
| `jobs[].location` | The primary workplace city or location specified for the role. |
| `jobs[].fields[].value` | The text value assigned to a custom attribute listed on the job card. |

### Notes

- Pagination is offset-based; provide `offset: 0` for the first request and use the returned `next_offset` value for subsequent pages.
- The `career_site` parameter accepts base domain URLs, search page URLs with existing query strings, or direct job posting links.
- Pass a listing's `url` or `job_id` to [successfactors/get-job](/apis/successfactors/get-job) to retrieve the complete job description text and unparsed posting data.
- Career sites backed by client-side widgets fall back to sitemap search, which leaves `title` null and does not support the `filters` parameter.
- Data comes from SuccessFactors Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/successfactors/search-jobs.json`](../../../catalog/models/successfactors/search-jobs.json) · Store page: https://www.sandbase.ai/model/successfactors/search-jobs
