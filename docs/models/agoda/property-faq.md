# Agoda Property Faq API: pricing, parameters and code examples

`agoda/property-faq` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Quick facts and policy Q&A for a known property id.

## Pricing

- **$0.01 per call** (USD)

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

Agoda's generated FAQ for one property (facilities, nearby places, average rates, policies). Questions keep Agoda's '[hotel_name]' placeholder; answers are rendered. An empty list for a known property is an empty success; an unknown id is not_found.

### When to use

Quick facts and policy Q&A for a known property id.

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

### Notes

- Data comes from Agoda through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-faq.json`](../../../catalog/models/agoda/property-faq.json) · Store page: https://www.sandbase.ai/model/agoda/property-faq
