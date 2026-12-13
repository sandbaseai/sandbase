# BBB Complaints API: pricing, parameters and code examples

`bbb/complaints` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

One page (10) of the public complaint history for a BBB business identified by profile URL or bbb_id + business_id: complaint type, status, date, redacted text and business/consumer responses, with per-type and…

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/complaints"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/complaints', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/complaints", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/complaints", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bbb/complaints` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS www.bbb.org/{us\|ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id.  |
| `page` | number |  | Page number, 1 to 100 (10 per page, newest first).  |
| `bbb_id` | string |  | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id.  |
| `status` | string |  | BBB complaint status slug as returned in filters.status.  |
| `country` | string |  | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone.  |
| `business_id` | string |  | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id.  |
| `complaint_type` | string |  | BBB complaint type slug as returned in filters.type.  |

## Details

This API retrieves public complaint records, resolution histories, and category counts for a Better Business Bureau business profile. Each successful response provides up to 10 complaints alongside aggregate totals covering all-time, 3-year, and 12-month periods. Requests require either a direct BBB profile URL or both a BBB office ID and business ID.

### Use cases

- Analyzing consumer dispute trends and recurring product failure issues for target merchants.
- Evaluating merchant dispute resolution rates and response consistency during vendor due diligence.
- Benchmarking competitor complaint volumes and resolution statuses across 12-month and 3-year windows.
- Verifying that customer issues were formally answered or resolved according to BBB tracking standards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | HTTPS www.bbb.org/{us/ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id. |
| `bbb_id` | string | No | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id. |
| `business_id` | string | No | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id. |
| `country` | string | No | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone. |
| `page` | number | No | Page number, 1 to 100 (10 per page, newest first). |
| `complaint_type` | string | No | BBB complaint type slug as returned in filters.type. |
| `status` | string | No | BBB complaint status slug as returned in filters.status. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0610c1eceb3ddf17d59b19f3843aaf646a612dc7cddb713799e0e71c01855168",
      "capability": "businesses/complaints",
      "error": {
        "code": "missing_option",
        "message": "businesses/complaints requires one of url or bbb_id.",
        "status": 400
      },
      "feedbackRef": "aKNBrx8B_iC",
      "feedbackToken": "v1.WyIwNjEwYzFlY2ViM2RkZjE3ZDU5YjE5ZjM4NDNhYWY2NDZhNjEyZGM3Y2RkYjcxMzc5OWUwZTcxYzAxODU1MTY4IiwiYmJiLWJ1c2luZXNzLXByb2ZpbGVzLXJhdGluZ3MtY29tcGxhaW50IiwiYnVzaW...",
      "provider": "bbb-business-profiles-ratings-complaint"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique alphanumeric execution identifier assigned to the request. |
| `alexandria[].capability` | Downstream endpoint capability called, such as businesses/complaints. |
| `alexandria[].error.code` | Short machine-readable error string returned when request parameters are invalid. |
| `alexandria[].error.message` | Text explanation describing why the request could not be fulfilled. |
| `alexandria[].error.status` | HTTP status code corresponding to the error, such as 400. |
| `alexandria[].feedbackRef` | Short alphanumeric tracking token used to reference this specific query. |
| `alexandria[].feedbackToken` | Encoded security and diagnostic string associated with the API call. |
| `alexandria[].provider` | Identifier of the internal provider servicing the BBB complaint request. |

### Notes

- You must supply either a full BBB profile `url` or both `bbb_id` and `business_id`, which can be retrieved using [bbb/search](/apis/bbb/search).
- Pagination is controlled via the `page` parameter from 1 to 100, returning 10 complaints per page sorted newest first.
- Optional filters `complaint_type` and `status` accept slug strings to narrow results to specific issue categories or resolution states.
- To access overall rating grades, accreditation status, or general profile metadata, use [bbb/profile](/apis/bbb/profile).
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/complaints.json`](../../../catalog/models/bbb/complaints.json) · Store page: https://www.sandbase.ai/model/bbb/complaints
