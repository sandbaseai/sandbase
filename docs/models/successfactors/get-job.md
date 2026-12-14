# SuccessFactors Jobs Get Job API: pricing, parameters and code examples

`successfactors/get-job` · data API · SAP SuccessFactors · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs job_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "successfactors/get-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('successfactors/get-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("successfactors/get-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "successfactors/get-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/successfactors/get-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A posting URL: https://{career site}/[site path/]job/{slug}/{id}/, where id is numeric (1425737233) or requisition id plus locale (141923-en_US). Alternative to career_site + job_id.  |
| `job_id` | string |  | A search_jobs job_id. Requires career_site. Pattern: ^[0-9]{1,15}(-[a-z]{2,3}_[A-Z]{2})?$.  |
| `locale` | string |  | Language version to read, e.g. en_US; defaults to the posting's own. Pattern: ^[a-z]{2,3}_[A-Z]{2}$.  |
| `career_site` | string |  | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and…  |

## Details

Read one posting from a SuccessFactors career site: title, posting and requisition ids, location, posted and valid-through dates (schema.org JobPosting microdata), employment type and every labelled field the posting page shows, hiring organization, job segments, apply URL and the full description as text and HTML.

### When to use

With a pasted SuccessFactors posting URL (https://{site}/[...]/job/{slug}/{id}/), or career_site plus a search_jobs job_id.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/successfactors/get-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `career_site` | string | No | Any URL of an employer's SuccessFactors career site (custom domain such as https://jobs.fraunhofer.de/, https://careers.ey.com/ or https://basf.jobs/; a bare domain, a /search/ results URL with q, locationsearch and optionsFacetsDD_* parameters, or a posting URL are fine). Requires job_id. |
| `job_id` | string | No | A search_jobs job_id. Requires career_site. Pattern: ^[0-9]{1,15}(-[a-z]{2,3}_[A-Z]{2})?$. |
| `locale` | string | No | Language version to read, e.g. en_US; defaults to the posting's own. Pattern: ^[a-z]{2,3}_[A-Z]{2}$. |
| `url` | string | No | A posting URL: https://{career site}/[site path/]job/{slug}/{id}/, where id is numeric (1425737233) or requisition id plus locale (141923-en_US). Alternative to career_site + job_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "apply_url": "https://jobs.fraunhofer.de/talentcommunity/apply/765197101/?locale=de_DE",
  "attribution": "Source: the named employer's SAP SuccessFactors career site",
  "career_site": {
    "host": "jobs.fraunhofer.de",
    "url": "https://jobs.fraunhofer.de/"
  },
  "description_html": "<span class=\"rtltextaligneligible\" data-careersite-propertyid=\"description\" itemprop=\"description\" lang=\"de-DE\" xml:lang=\"de-DE\">\n                <span class...",
  "description_text": "Die besondere Stärke des Fraunhofer-Instituts für Elektronische Nanosysteme ENAS liegt in der Entwicklung von Smart Systems - sogenannten intelligenten Syste...",
  "employment_type": null,
  "fields": [
    {
      "key": "city",
      "label": "Ort",
      "value": "Chemnitz"
    }
  ],
  "hiring_organization": "Fraunhofer-Gesellschaft",
  "job_id": "765197101",
  "job_segments": [
    "Administrative Assistant"
  ],
  "layout": "classic",
  "locale": "de_DE",
  "location": "Chemnitz, DE, 09126",
  "observed_at_ms": 1791538994451,
  "posted_date": "2026-09-11",
  "posted_text": "11.09.2026",
  "requisition_id": null,
  "title": "Initiativbewerbung administrative Fachkräfte",
  "url": "https://jobs.fraunhofer.de/job/Chemnitz-Initiativbewerbung-administrative-Fachkr%C3%A4fte-09126/765197101/",
  "valid_through": null
}
```

### Notes

- Data comes from SuccessFactors Jobs and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/successfactors/get-job.json`](../../../catalog/models/successfactors/get-job.json) · Store page: https://www.sandbase.ai/model/successfactors/get-job
