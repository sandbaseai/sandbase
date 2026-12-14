# Workable Company Jobs API: pricing, parameters and code examples

`workable/company-jobs` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/company-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/company-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/company-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/company-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Short company id from jobs.workable.com/company/<id>/, or the account UUID search returns as company.id. Pattern: ^[A-Za-z0-9-]{8,64}$.  |
| `url` | string |  | Pasted company page URL instead of id.  |
| `cursor` | string |  | next_cursor from the previous page; return the same id or url with it.  |

## Details

One employer's profile on the public Workable job board and its published postings, by company id (the short id in jobs.workable.com/company/<id>/, or the account UUID search returns as company.id) or a pasted company URL: name, website, logo, about text, total posting count and 20 postings per page in the same shape as search items.

### When to use

List every board posting of an employer found through search (pass its company.id) or from a pasted jobs.workable.com/company/ URL. Pass next_cursor back as cursor for the next page; use board_job for one posting's full text. For an employer's own careers page use employer_jobs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page; return the same id or url with it. |
| `id` | string | No | Short company id from jobs.workable.com/company/<id>/, or the account UUID search returns as company.id. Pattern: ^[A-Za-z0-9-]{8,64}$. |
| `url` | string | No | Pasted company page URL instead of id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company": {
    "description_html": "<p>Simply put, our mission is to use innovative technology, to\ntransform operations at sea, to enable people and the planet to thrive.</p><p>We are using and...",
    "id": "4fd749ec-a03c-4b43-bb8d-d72b228d849f",
    "is_hidden": false,
    "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/712929/logo",
    "name": "Ocean Infinity",
    "summary": null,
    "url": "https://jobs.workable.com/company/aRQ2q8yapu851mu6dpxJ42/jobs-at-ocean-infinity",
    "website": "https://oceaninfinity.com/"
  },
  "items": [
    {
      "company": {
        "id": "4fd749ec-a03c-4b43-bb8d-d72b228d849f",
        "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/712929/logo",
        "name": "Ocean Infinity",
        "url": "https://jobs.workable.com/company/aRQ2q8yapu851mu6dpxJ42/jobs-at-ocean-infinity",
        "website": "https://oceaninfinity.com/"
      },
      "created_at": "2026-09-15T12:26:25.299Z",
      "employment_type": null,
      "id": "57b3663c-8113-4348-a892-bcdbdddace75",
      "is_featured": false,
      "language": "en",
      "location": {
        "city": "London",
        "country": "United Kingdom",
        "region": "England"
      },
      "locations": [
        "London, England, United Kingdom"
      ],
      "state": "published",
      "title": "Senior Platform Engineer",
      "updated_at": "2026-09-15T12:26:25.299Z",
      "url": "https://jobs.workable.com/view/bQ7ZNwnhtou2k8AvXvvHJV/hybrid-senior-platform-engineer-in-london-at-ocean-infinity",
      "workplace": "hybrid"
    }
  ],
  "next_cursor": null,
  "observed_at_ms": 1789390000000,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "total": 8
}
```

### Notes

- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/company-jobs.json`](../../../catalog/models/workable/company-jobs.json) · Store page: https://www.sandbase.ai/model/workable/company-jobs
