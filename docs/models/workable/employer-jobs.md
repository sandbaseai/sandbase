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

Returns a paginated list of published job openings from a specific employer's Workable careers portal. It requires either the employer's account slug or a full Workable careers page URL, with optional filters for location, workplace arrangement, work type, and keywords. Each result provides job metadata including titles, departments, locations, and direct application links.

### Use cases

- Sync active job postings from an employer's Workable careers portal into an external job directory.
- Monitor an employer's hiring volume and departmental growth over time.
- Retrieve direct application URLs for specific roles within an organization.
- Filter an employer's open roles by location and workplace model such as on-site or remote.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"account": "blueground"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "account": "blueground",
  "careers_url": "https://apply.workable.com/blueground/",
  "items": [
    {
      "account": "blueground",
      "account_uid": "91dbb93a-9802-4b3d-89b7-80e7243d0ba2",
      "application_url": "https://apply.workable.com/blueground/j/DF694D45CA/apply/",
      "code": null,
      "departments": [
        "City Core"
      ],
      "id": 4811050,
      "language": "en",
      "location": {
        "city": "New York",
        "country": "United States",
        "country_code": "US",
        "region": "New York"
      },
      "locations": [
        {
          "city": "New York",
          "country": "United States",
          "country_code": "US",
          "region": "New York"
        }
      ],
      "published_at": "2026-12-08T00:00:00.000Z",
      "remote": false,
      "shortcode": "DF694D45CA",
      "state": "published",
      "title": "Field Operations Lead - Apartment Turnovers & Maintenance",
      "url": "https://apply.workable.com/blueground/j/DF694D45CA/",
      "workplace": "on_site",
      "worktype": "full"
    }
  ],
  "next_cursor": null,
  "observed_at_ms": 1797262431448,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "total": 3
}
```

### Response fields

| Field | Meaning |
|---|---|
| `account` | The unique employer slug used in the Workable careers portal URL. |
| `careers_url` | The canonical URL to the employer's Workable careers page. |
| `items[].shortcode` | The alphanumeric identifier for the specific job posting. |
| `items[].title` | The title of the job posting. |
| `items[].departments[]` | Names of the corporate departments associated with the role. |
| `items[].location.country_code` | Two-letter ISO 3166-1 alpha-2 country code representing the role's primary location. |
| `items[].published_at` | ISO 8601 timestamp indicating when the job was published. |
| `items[].application_url` | The direct URL where candidates submit their application for the job. |
| `next_cursor` | Opaque pagination token to pass as the cursor parameter to fetch the next page of results, or null if on the last page. |
| `total` | The total number of job postings matching the query. |

### Notes

- Provide either the employer `account` slug or a careers portal `url`; filtering by `city` or `region` requires providing a valid two-letter `country_code`.
- Pagination advances 10 items per page by passing `next_cursor` from the response as the `cursor` parameter in the subsequent request alongside identical filters.
- To view full job descriptions and posting text, fetch individual roles using the [workable/employer-job](/apis/workable/employer-job) API.
- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/employer-jobs.json`](../../../catalog/models/workable/employer-jobs.json) · Store page: https://www.sandbase.ai/model/workable/employer-jobs
