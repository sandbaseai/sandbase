# CarGurus Get Listing API: pricing, parameters and code examples

`cargurus/get-listing` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_listings, to read the full record of one vehicle.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/get-listing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/get-listing', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/get-listing", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/get-listing", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cargurus/get-listing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A CarGurus listing URL, https://www.cargurus.com/details/{listing_id}[?...]. Give exactly one of listing_id, url or first_result_of.  |
| `listing_id` | number |  | CarGurus inventory listing id (listings[].listing_id from search_listings). Give exactly one of listing_id, url or first_result_of.  |
| `first_result_of` | object |  | Read the first organic (non-sponsored) listing of a search_listings query (page 1, 50-mile radius, best match) instead of naming one; for when any current listing of a vehicle near a ZIP will do. Give exactly one of…  |

## Details

This API retrieves the complete details of a single vehicle inventory listing from CarGurus, including pricing, deal ratings, specifications, VIN, vehicle history, and selling dealer information. Each request requires exactly one lookup method: a numeric listing ID, a listing URL, or a search parameter object to fetch the first organic result. Listings that have sold or expired return a not-found status.

### Use cases

- Fetching full vehicle options, mileage, and dealer fees after selecting a listing from cargurus/search-listings.
- Extracting dealer contact information, address, and operating hours from a pasted CarGurus listing URL.
- Checking NHTSA safety ratings, accident records, and vehicle history details for a specific listing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/get-listing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `first_result_of` | object | No | Read the first organic (non-sponsored) listing of a search_listings query (page 1, 50-mile radius, best match) instead of naming one; for when any current listing of a vehicle near a ZIP will do. Give exactly one of listing_id, url or first_result_of. |
| `listing_id` | number | No | CarGurus inventory listing id (listings[].listing_id from search_listings). Give exactly one of listing_id, url or first_result_of. |
| `url` | string | No | A CarGurus listing URL, https://www.cargurus.com/details/{listing_id}[?...]. Give exactly one of listing_id, url or first_result_of. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "e5343b6f539bdb59f4cce25d9cc4788ab4d4db2cbf54ab2bb2baf51299148f80",
      "capability": "vehicles/get_listing",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide exactly one of listing_id, url or first_result_of",
        "status": 400
      },
      "feedbackRef": "a9xqzLl7xQs",
      "feedbackToken": "v1.WyJlNTM0M2I2ZjUzOWJkYjU5ZjRjY2UyNWQ5Y2M0Nzg4YWI0ZDRkYjJjYmY1NGFiMmJiMmJhZjUxMjk5MTQ4ZjgwIiwiY2FyZ3VydXMtY29tIiwidmVoaWNsZXMvZ2V0X2xpc3RpbmciLDE3OTcxNTA1Mz...",
      "provider": "cargurus-com",
      "providerRequestId": "2885d9c2-10e9-4311-9f84-1405fd183315",
      "workflowRunId": "2885d9c2-10e9-4311-9f84-1405fd183315"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the execution record. |
| `alexandria[].capability` | Internal operation name indicating the action executed, such as vehicles/get_listing. |
| `alexandria[].error.code` | Short machine-readable error string identifying the failure reason. |
| `alexandria[].error.message` | Text explanation describing the validation failure or error condition. |
| `alexandria[].error.status` | HTTP status code representing the outcome of the capability execution. |
| `alexandria[].provider` | Target service identifier for the data source, cargurus-com. |
| `alexandria[].workflowRunId` | UUID assigned to track the specific execution workflow. |

### Notes

- Requests must provide exactly one of listing_id, url, or first_result_of; omitting all or passing multiple parameters triggers a 400 invalid_option error.
- To obtain listing IDs from a search query before requesting details, use [cargurus/search-listings](/apis/cargurus/search-listings).
- Listings that have been sold or have expired cannot be retrieved and return a not_found error.
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/get-listing.json`](../../../catalog/models/cargurus/get-listing.json) · Store page: https://www.sandbase.ai/model/cargurus/get-listing
