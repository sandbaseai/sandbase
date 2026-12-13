# Best Buy Availability API: pricing, parameters and code examples

`bestbuy/availability` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get shipping, delivery and pickup promises for a SKU, ZIP code and store.

## Pricing

- **$0.01 per call** (USD)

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

Get shipping, delivery and pickup promises for a SKU, ZIP code and store. pickup_summary gives each pickup record an explicit available, unconfirmed (eligible but undated) or unavailable status and its fulfillment_type (PICKUP from store stock or SHIP_TO_LOCATION, shipped to the store for pickup). Quantities are upstream indicators, not verified stock counts.

### When to use

Get shipping, delivery and pickup promises for a SKU, ZIP code and store. pickup_summary gives each pickup record an explicit available, unconfirmed (eligible but undated) or unavailable status and its fulfillment_type (PICKUP from store stock or SHIP_TO_LOCATION, shipped to the store for pickup). Quantities are upstream indicators, not verified stock counts.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "buttons": [
    {
      "buttonState": "SEE_DETAILS",
      "condition": "NEW",
      "displayText": "See Details",
      "fulfillmentOption": null,
      "hyperlinkUrl": null,
      "planButtonState": null,
      "planDisplayText": null,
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
  "observed_at_ms": 1795084663439,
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
          "pickupEligible": true,
          "preorderable": null,
          "promiseByStreetDate": null,
          "quantity": null,
          "restrictions": null,
          "whenAvailableFlag": null
        }
      ],
      "maximumDistanceChecked": 218.6,
      "nearbyLocation": null,
      "nearbyLocations": [
        {
          "availability": [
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
              "pickupEligible": true,
              "preorderable": null,
              "promiseByStreetDate": null,
              "quantity": null,
              "restrictions": null,
              "whenAvailableFlag": null
            }
          ],
          "distance": 6.2,
          "installationEligible": null,
          "store": {
            "city": "Maplewood",
            "name": "Maplewood",
            "storeId": "10",
            "zip": "55109"
          }
        }
      ],
      "numberOfStoresChecked": 25,
      "sku": "6507524",
      "store": {
        "city": "Roseville",
        "name": "Roseville",
        "storeId": "7",
        "zip": "55113"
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
      "pickup_eligible": true,
      "promise": "Pickup eligibility reported without a pickup date; not confirmed by Best Buy",
      "quantity_indicator": null,
      "status": "unconfirmed",
      "store_id": "7",
      "store_name": "Roseville"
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
          "preorderable": null,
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

### Notes

- Data comes from Best Buy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/availability.json`](../../../catalog/models/bestbuy/availability.json) · Store page: https://www.sandbase.ai/model/bestbuy/availability
