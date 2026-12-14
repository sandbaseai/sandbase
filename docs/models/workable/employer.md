# Workable Employer API: pricing, parameters and code examples

`workable/employer` · data API · Workable · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "workable/employer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('workable/employer', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("workable/employer", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "workable/employer", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/workable/employer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `account` | string |  | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$.  |

## Details

One employer's Workable careers page summary by account slug, careers URL or apply.workable.com/api/v1/widget/accounts/<account> URL: name, about text, published job count, and the departments, locations, work types and workplaces its careers page offers as filters.

### When to use

Resolve a careers URL or slug to the employer and learn which country/city, worktype and workplace values employer_jobs can filter on.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/workable/employer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `account` | string | No | Pattern: ^[a-z0-9][a-z0-9-]{0,63}$. |
| `url` | string | No | Url. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "account": "blueground",
  "careers_url": "https://apply.workable.com/blueground/",
  "departments": [
    {
      "id": 435335,
      "job_count": 16,
      "name": "City Core",
      "parent_id": null
    }
  ],
  "description_html": "<p><strong>Blueground</strong> is a global proptech company that is reinventing the way people live!</p>\n<p>With its curated network of thousands of quality,...",
  "job_count": 5,
  "locations": [
    {
      "city": null,
      "country": "United States",
      "country_code": "US",
      "display": "United States",
      "region": null
    }
  ],
  "name": "Blueground",
  "observed_at_ms": 1789390000000,
  "source": "workable.com",
  "terms_url": "https://www.workable.com/terms",
  "workplaces": [
    "on_site"
  ],
  "worktypes": [
    "full"
  ]
}
```

### Notes

- Data comes from Workable and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/workable/employer.json`](../../../catalog/models/workable/employer.json) · Store page: https://www.sandbase.ai/model/workable/employer
