# Best Buy Availability API: pricing, parameters and code examples

`bestbuy/availability` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get shipping, delivery and pickup promises for a SKU, ZIP code and store.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/availability", "sku": "6507524", "store_id": "7", "zip_code": "55423"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/availability', {'sku': '6507524', 'store_id': '7', 'zip_code': '55423'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/availability", {
  "sku": "6507524",
  "store_id": "7",
  "zip_code": "55423"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/availability", sandbase.Params{
	"sku": "6507524",
	"store_id": "7",
	"zip_code": "55423",
})
```

Same call via the path form: `POST /v1/api/bestbuy/availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string | yes | Pattern: ^[0-9]{6,8}$.  |
| `store_id` | string | yes | Pattern: ^[0-9]{1,6}$.  |
| `zip_code` | string | yes | Pattern: ^[0-9]{5}$.  |

## Details

The Best Buy Availability API returns shipping, scheduled delivery, and store pickup options for a given product. It requires a SKU, a store identifier, and a five-digit US ZIP code to evaluate fulfillment feasibility. The response provides structured promises alongside consolidated pickup availability summaries.

### Use cases

- Display real-time in-store pickup options and estimated ready times for a selected retail location.
- Check standard shipping eligibility and scheduled home delivery options for a customer's postal code.
- Determine store-level out-of-stock states to hide unavailable checkout actions on product pages.
- Differentiate between immediate stock on hand (PICKUP) and items needing store transfer (SHIP_TO_LOCATION).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "6507524", "store_id": "7", "zip_code": "55423"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sku` | string | Yes | Pattern: ^[0-9]{6,8}$. |
| `store_id` | string | Yes | Pattern: ^[0-9]{1,6}$. |
| `zip_code` | string | Yes | Pattern: ^[0-9]{5}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buttons": [
    {
      "buttonState": "SOLD_OUT",
      "condition": "NEW",
      "displayText": "Unavailable Nearby",
      "fulfillmentOption": null,
      "hyperlinkUrl": null,
      "planButtonState": "SOLD_OUT",
      "planDisplayText": "Sold Out",
      "secondaryButtonState": null,
      "secondaryDisplayText": null,
      "skuId": "6507524"
    }
  ],
  "country": "US",
  "delivery": [
    {
      "deliveryAvailability": [
        {
          "backordered": null,
          "condition": "NEW",
          "deliverable": null,
          "deliveryEligible": false,
          "deliveryServices": null,
          "deliverySlots": null,
          "dropoffAppointmentType": null,
          "forceSkipScheduling": null,
          "forceSkipSchedulingReasonCode": null,
          "homeDeliveryDisplayDateType": null,
          "inStoreOnly": false,
          "installationAppointmentType": null,
          "installationEligible": false,
          "installationSlots": null,
          "productAppointmentType": null,
          "restrictions": null,
          "salLocationId": null
        }
      ],
      "destinationZipCode": "55423",
      "sku": "6507524"
    }
  ],
  "observed_at_ms": 1797150526539,
  "pickup": [
    {
      "installationEligible": null,
      "ispuAvailability": [
        {
          "backordered": null,
          "condition": "NEW",
          "displayDateType": null,
          "downloadEligible": null,
          "emailEligible": null,
          "fulfillDate": null,
          "fulfillmentType": null,
          "inStoreOnly": false,
          "inStoreServices": null,
          "instoreInventoryAvailable": false,
          "maxDate": null,
          "minDate": null,
          "minPickupInHours": null,
          "pickupEligible": false,
          "preorderable": null,
          "promiseByStreetDate": null,
          "quantity": null,
          "restrictions": null,
          "whenAvailableFlag": null
        }
      ],
      "maximumDistanceChecked": null,
      "nearbyLocation": null,
      "nearbyLocations": null,
      "numberOfStoresChecked": null,
      "sku": "6507524",
      "store": {
        "city": null,
        "name": null,
        "storeId": "7",
        "zip": null
      }
    }
  ],
  "pickup_summary": [
    {
      "distance": null,
      "earliest_date": null,
      "fulfillment_type": null,
      "in_store_inventory": false,
      "latest_date": null,
      "min_pickup_in_hours": null,
      "pickup_eligible": false,
      "promise": "Not available for store pickup",
      "quantity_indicator": null,
      "status": "unavailable",
      "store_id": "7",
      "store_name": null
    }
  ],
  "shipping": [
    {
      "abTestMetadata": null,
      "destinationZipCode": "55423",
      "shippingAvailability": [
        {
          "backordered": null,
          "condition": "NEW",
          "customerLOSGroup": null,
          "defaultCustomerLosGroupId": null,
          "directToBoxEligible": false,
          "downloadEligible": false,
          "emailEligible": false,
          "fulfillByVendor": false,
          "inStoreOnly": false,
          "installationEligible": false,
          "levelOfServices": null,
          "preorderable": false,
          "promiseByStreetDate": null,
          "restrictions": null,
          "shippingEligible": false,
          "whenAvailableFlag": null
        }
      ],
      "sku": "6507524"
    }
  ],
  "sku": "6507524",
  "store_id": "7",
  "zip_code": "55423"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `buttons[].buttonState` | The commerce action state for the product UI, such as 'SOLD_OUT'. |
| `delivery[].deliveryAvailability[].deliveryEligible` | A boolean indicating whether the item qualifies for scheduled home delivery to the specified ZIP code. |
| `pickup_summary[].status` | Normalized pickup availability state, with values such as 'available', 'unconfirmed', or 'unavailable'. |
| `pickup_summary[].fulfillment_type` | The pickup fulfillment method, either 'PICKUP' for store stock or 'SHIP_TO_LOCATION' for transit to the store. |
| `pickup_summary[].in_store_inventory` | A boolean flag indicating if the product is physically on hand in the store's current stock. |
| `pickup_summary[].promise` | Human-readable messaging explaining the pickup fulfillment timeline or restriction. |
| `shipping[].shippingAvailability[].shippingEligible` | A boolean indicating whether the item can be shipped directly to the destination ZIP code. |
| `observed_at_ms` | Unix timestamp in milliseconds when the availability snapshot was captured. |

### Notes

- Requires a 6-to-8 digit numeric `sku`, a 1-to-6 digit numeric `store_id`, and a 5-digit US `zip_code`.
- Store quantities and indicators reflect upstream estimates rather than exact, verified stock counts.
- To look up nearby store IDs before checking availability, use the [bestbuy/stores](/apis/bestbuy/stores) API.
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/availability.json`](../../../catalog/models/bestbuy/availability.json) · Store page: https://www.sandbase.ai/model/bestbuy/availability
