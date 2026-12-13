# BBB Reviews API: pricing, parameters and code examples

`bbb/reviews` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

One page (10) of BBB customer reviews for a business identified by profile URL or bbb_id + business_id: star rating, reviewer display name, date, text and business/customer follow-up responses, plus the profile's…

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/reviews"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/reviews', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/reviews", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/reviews", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bbb/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS www.bbb.org/{us\|ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id.  |
| `page` | number |  | Page number, 1 to 100 (10 per page, newest first).  |
| `bbb_id` | string |  | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id.  |
| `country` | string |  | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone.  |
| `business_id` | string |  | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id.  |

## Details

This API retrieves a page of 10 customer reviews, overall star ratings, review counts, and response threads from Better Business Bureau (BBB) profiles. Requests require either a full BBB profile URL or a combination of the BBB office ID and business ID. It supports paginating through up to 100 pages of customer reviews sorted newest first.

### Use cases

- Monitor recent BBB customer feedback and rating trends for a specific business.
- Track business responses and resolutions to negative customer reviews.
- Aggregate star ratings and total review counts for business reputation dashboards.
- Audit customer satisfaction and sentiment across multiple regional competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/reviews" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "83c6d66d2526b6893ffad52c890d23da92495598c18b885684c6a55df100fa01",
      "capability": "businesses/reviews",
      "error": {
        "code": "missing_option",
        "message": "businesses/reviews requires one of url or bbb_id.",
        "status": 400
      },
      "feedbackRef": "agwHvfFeueq",
      "feedbackToken": "v1.WyI4M2M2ZDY2ZDI1MjZiNjg5M2ZmYWQ1MmM4OTBkMjNkYTkyNDk1NTk4YzE4Yjg4NTY4NGM2YTU1ZGYxMDBmYTAxIiwiYmJiLWJ1c2luZXNzLXByb2ZpbGVzLXJhdGluZ3MtY29tcGxhaW50IiwiYnVzaW...",
      "provider": "bbb-business-profiles-ratings-complaint"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of result objects returned by the query. |
| `alexandria[].alexandriaId` | Unique internal identifier string assigned to the execution request. |
| `alexandria[].capability` | The specific capability invoked, indicating the reviews endpoint. |
| `alexandria[].error` | Error object populated when the request fails validation or execution. |
| `alexandria[].error.code` | Machine-readable error classification code. |
| `alexandria[].error.message` | Human-readable explanation of why the request failed. |
| `alexandria[].error.status` | HTTP-style status code representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Reference key used to trace feedback or execution issues. |
| `alexandria[].feedbackToken` | Encoded feedback token string associated with the operation. |
| `alexandria[].provider` | The internal upstream provider handle that processed the request. |

### Notes

- You must supply either the full `url` parameter or both `bbb_id` and `business_id` together, which can be discovered using [bbb/search](/apis/bbb/search).
- Pagination is handled via the `page` parameter, supporting integer values from 1 to 100 with 10 reviews returned per page.
- For general business details or formal complaint filings, use [bbb/profile](/apis/bbb/profile) or [bbb/complaints](/apis/bbb/complaints).
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/reviews.json`](../../../catalog/models/bbb/reviews.json) · Store page: https://www.sandbase.ai/model/bbb/reviews
