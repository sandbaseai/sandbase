# Workable Board Job API: pricing, parameters and code examples

`workable/board-job` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full text of a posting found with search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/board-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/board-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/board-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/board-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/board-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Job UUID from search, or the short id in jobs.workable.com/view/<id>/. Pattern: ^[A-Za-z0-9-]{8,64}$.  |
| `url` | string |  | Url.  |

## Details

One posting on the public Workable job board by job id (UUID or the short id in the URL) or a pasted jobs.workable.com/view/ URL: full HTML description, requirements and benefits, company, location, department, timestamps and the external application link when the employer uses one.

### When to use

Full text of a posting found with search. For a posting on an employer's own careers page use employer_job.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/board-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | No | Job UUID from search, or the short id in jobs.workable.com/view/<id>/. Pattern: ^[A-Za-z0-9-]{8,64}$. |
| `url` | string | No | Url. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "benefits_html": "<p>*Salary: £100,000 Per Annum*</p>",
  "company": {
    "id": "4fd749ec-a03c-4b43-bb8d-d72b228d849f",
    "logo_url": "https://workablehr.s3.amazonaws.com/uploads/account/logo/712929/logo",
    "name": "Ocean Infinity",
    "url": "https://jobs.workable.com/company/aRQ2q8yapu851mu6dpxJ42/jobs-at-ocean-infinity",
    "website": "https://oceaninfinity.com/"
  },
  "created_at": "2026-09-15T12:26:25.299Z",
  "department": null,
  "description_html": "<p>At <strong>Ocean Infinity</strong>, we're on a bold mission to subsea data using innovative technology.</p><p>Using cutting-edge robotics, autonomous tech...",
  "employment_type": null,
  "id": "57b3663c-8113-4348-a892-bcdbdddace75",
  "is_featured": false,
  "language": "en",
  "linkout_url": null,
  "location": {
    "city": "London",
    "country": "United Kingdom",
    "region": "England"
  },
  "locations": [
    "London, England, United Kingdom"
  ],
  "observed_at_ms": 1789390000000,
  "requirements_html": "<p><strong>What you will do! 🚀</strong></p><ul><li>Design and evolve core platform systems, Contribute to architecture &amp; implementation strategy of cloud...",
  "source": "workable.com",
  "state": "published",
  "summary": "<p>At <strong>Ocean Infinity</strong>, we're on a bold mission to subsea data using innovative technology.</p><p>Using cutting-edge robotics, autonomous tech...",
  "terms_url": "https://www.workable.com/terms",
  "title": "Senior Platform Engineer",
  "updated_at": "2026-09-15T12:26:25.299Z",
  "url": "https://jobs.workable.com/view/bQ7ZNwnhtou2k8AvXvvHJV/hybrid-senior-platform-engineer-in-london-at-ocean-infinity",
  "workplace": "hybrid"
}
```

### Notes

- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/board-job.json`](../../../catalog/models/workable/board-job.json) · Store page: https://www.sandbase.ai/model/workable/board-job
