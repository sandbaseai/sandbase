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

Read one CarGurus listing by its listing id, a pasted /details/{id} URL, or as the first organic result of a search near a ZIP: title, VIN, year/make/model/trim, price and base price in USD with CarGurus' expected price, deal rating and score, mileage, description, options, pictures, listing and vehicle history, NHTSA safety ratings, fuel economy, disclosed dealer fees, the site's specification sections and the selling dealer (address, coordinates, phone, website, hours, rating). A listing that has sold or expired is not_found.

### When to use

After search_listings, to read the full record of one vehicle. Also accepts a pasted https://www.cargurus.com/details/{id} URL.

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

### Notes

- Data comes from CarGurus through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/get-listing.json`](../../../catalog/models/cargurus/get-listing.json) · Store page: https://www.sandbase.ai/model/cargurus/get-listing
