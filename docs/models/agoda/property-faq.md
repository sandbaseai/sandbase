# Agoda Property Faq API: pricing, parameters and code examples

`agoda/property-faq` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Quick facts and policy Q&A for a known property id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/property-faq", "property_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/property-faq', {'property_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/property-faq", {
  "property_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/property-faq", sandbase.Params{
	"property_id": 10,
})
```

Same call via the path form: `POST /v1/api/agoda/property-faq` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `property_id` | number | yes | Property id.  |

## Details

This API retrieves property-specific frequently asked questions, answers, and policies such as check-in times, tour services, and extra bed rules. It requires a numeric property_id in the request body. Returned question texts contain a template token for the hotel name, while answers contain rendered details.

### Use cases

- Displaying hotel policies and check-in times on property details pages.
- Powering customer support bots with instant answers regarding amenities and services.
- Checking child policy and crib availability prior to guest checkout.
- Verifying property services such as excursion assistance or airport shuttles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/property-faq" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `property_id` | number | Yes | Property id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "faqs": [
    {
      "answer": "Yes, [hotel_name] provides a ticket service.",
      "category": "faq_property_ai",
      "question": "Can [hotel_name] help with booking local tours or excursions?",
      "question_id": "6004315396737469505"
    }
  ],
  "observed_at_ms": 1797150514521,
  "property_id": 10,
  "source_url": "https://www.agoda.com/search?hotel=10&selectedproperty=10"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of FAQ items returned in the response. |
| `faqs[]` | List of FAQ entries available for the property. |
| `faqs[].question_id` | Unique numeric string identifying the question template. |
| `faqs[].category` | Classification key for the FAQ entry, such as faq_property_ai. |
| `faqs[].question` | Text of the question, containing the unreplaced [hotel_name] placeholder. |
| `faqs[].answer` | Rendered answer text detailing the property's specific policy or amenity. |
| `property_id` | Unique numeric identifier of the accommodation. |
| `observed_at_ms` | Unix timestamp in milliseconds recorded when the property FAQ was retrieved. |
| `source_url` | Direct URL to the Agoda property search page for this listing. |

### Notes

- You can discover valid property identifiers using [agoda/search](/apis/agoda/search).
- If a property ID exists but has no generated FAQs, the API returns a successful response with an empty faqs array; unknown IDs return a not found response.
- The question field retains the literal placeholder [hotel_name], which client applications should replace with the property title before rendering.
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-faq.json`](../../../catalog/models/agoda/property-faq.json) · Store page: https://www.sandbase.ai/model/agoda/property-faq
