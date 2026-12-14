# Workable Employer Jobs API: pricing, parameters and code examples

`workable/employer-jobs` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List an employer's open roles when you know its Workable account slug or careers URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer-jobs', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/employer-jobs", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/employer-jobs", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/employer-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Pasted careers page URL (apply.workable.com/<account>/, <account>.workable.com, a /j/<SHORTCODE> link or an /api/v1/widget/accounts/<account> URL) instead of account.  |
| `city` | string |  | City name as the careers page spells it; needs country_code.  |
| `query` | string |  | Query.  |
| `cursor` | string |  | next_cursor from the previous page; return the same filters with it.  |
| `region` | string |  | State or region name as the careers page spells it; needs country_code.  |
| `account` | string |  | Employer slug as in apply.workable.com/<account>/. Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |
| `worktype` | array |  | Worktype.  |
| `workplace` | array |  | Workplace.  |
| `country_code` | string |  | ISO 3166-1 alpha-2 country, e.g. US, GR. Pattern: ^[A-Z]{2}$.  |

## Details

Published jobs on one employer's Workable careers page (apply.workable.com/<account>/ or a legacy <account>.workable.com page), filtered by keyword, country/region/city, work type and workplace; 10 per page with shortcode, title, locations, department, post date, posting URL and application URL. next_cursor walks the whole board (the careers page's load-more).

### When to use

List an employer's open roles when you know its Workable account slug or careers URL. Pass next_cursor back as cursor with the same filters. Use employer for the account's departments and locations, employer_job for one posting's text.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Employer slug as in apply.workable.com/<account>/. Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `city` | string | No | City name as the careers page spells it; needs country_code. |
| `country_code` | string | No | ISO 3166-1 alpha-2 country, e.g. US, GR. Pattern: ^[A-Z]{2}$. |
| `cursor` | string | No | next_cursor from the previous page; return the same filters with it. |
| `query` | string | No | Query. |
| `region` | string | No | State or region name as the careers page spells it; needs country_code. |
| `url` | string | No | Pasted careers page URL (apply.workable.com/<account>/, <account>.workable.com, a /j/<SHORTCODE> link or an /api/v1/widget/accounts/<account> URL) instead of account. |
| `workplace` | array<string> | No | Workplace. |
| `worktype` | array<string> | No | Worktype. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "account": "blueground",
  "careers_url": "https://apply.workable.com/blueground/",
  "items": [
    {
      "account": "blueground",
      "account_uid": "91dbb93a-9802-4b3d-89b7-80e7243d0ba2",
      "application_url": "https://apply.workable.com/blueground/j/08717EF2F6/apply/",
      "code": null,
      "departments": [
        "Shared Services"
      ],
      "id": 6083341,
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
      "published_at": "2026-09-10T00:00:00.000Z",
      "remote": false,
      "shortcode": "08717EF2F6",
      "state": "published",
      "title": "Senior Product Designer & Builder",
      "url": "https://apply.workable.com/blueground/j/08717EF2F6/",
      "workplace": "hybrid",
      "worktype": "full"
    }
  ],
  "next_cursor": "WzE3NjIzODcyMDAwMDAsNTI3Njk4OF0=",
  "observed_at_ms": 1789390000000,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "total": 20
}
```

### Notes

- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/employer-jobs.json`](../../../catalog/models/workable/employer-jobs.json) · Store page: https://www.sandbase.ai/model/workable/employer-jobs
