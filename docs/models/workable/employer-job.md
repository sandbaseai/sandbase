# Workable Employer Job API: pricing, parameters and code examples

`workable/employer-job` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full text, application link and application questions for a job listed by employer_jobs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer-job"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer-job', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/employer-job", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/employer-job", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/employer-job` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `account` | string |  | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |
| `shortcode` | string |  | Ten-character shortcode from employer_jobs. Pattern: ^[A-Fa-f0-9]{10}$.  |

## Details

One posting on an employer's Workable careers page by account and shortcode, or a pasted apply.workable.com/<account>/j/<SHORTCODE>/ URL (application page included), apply.workable.com/j/<SHORTCODE> short link, or legacy <account>.workable.com/jobs/<id> link: full HTML description, requirements and benefits, locations, department, work type, post date, posting and application URLs, and the application form's questions.

### When to use

Full text, application link and application questions for a job listed by employer_jobs. Read only: it never submits an application.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer-job" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `shortcode` | string | No | Ten-character shortcode from employer_jobs. Pattern: ^[A-Fa-f0-9]{10}$. |
| `url` | string | No | Url. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "account": "blueground",
  "account_uid": "91dbb93a-9802-4b3d-89b7-80e7243d0ba2",
  "application_form": [
    {
      "fields": [
        {
          "file_types": null,
          "helper": null,
          "id": "firstname",
          "label": "First name",
          "max_length": 127,
          "options": null,
          "required": true,
          "type": "text"
        }
      ],
      "name": "Personal information"
    }
  ],
  "application_url": "https://apply.workable.com/blueground/j/F31313C213/apply/",
  "benefits_html": "<p><strong>our Benefits:</strong></p><ul> <li>Competitive salary &amp; up to 15% annual bonus</li> <li>Flexible Paid Time Off</li> <li>Group Health Insurance...",
  "code": null,
  "departments": [
    "City Core"
  ],
  "description_html": "<h3>🌍 Redefining how people live.</h3><p>At <strong>Blueground,</strong> we believe that when your base is reliable, the world opens up. That’s why we’re bui...",
  "id": 4813321,
  "language": "en",
  "location": {
    "city": "Athens",
    "country": "Greece",
    "country_code": "GR",
    "region": "Attica"
  },
  "locations": [
    {
      "city": "Athens",
      "country": "Greece",
      "country_code": "GR",
      "region": "Attica"
    }
  ],
  "observed_at_ms": 1789390000000,
  "published_at": "2025-04-23T00:00:00.000Z",
  "remote": false,
  "requirements_html": "<ul><li>2–3 years of experience in a supervisory or team lead role—ideally in field ops, facilities, hospitality, or housekeeping</li></ul><ul> <li>Comfortab...",
  "shortcode": "F31313C213",
  "source": "workable.com",
  "state": "published",
  "terms_url": "https://www.workable.com/terms",
  "title": "PitStop Leader (Maintenance Technician)",
  "url": "https://apply.workable.com/blueground/j/F31313C213/",
  "workplace": "on_site",
  "worktype": "full"
}
```

### Notes

- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/employer-job.json`](../../../catalog/models/workable/employer-job.json) · Store page: https://www.sandbase.ai/model/workable/employer-job
