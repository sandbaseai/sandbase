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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 24,
  "faqs": [
    {
      "answer": "Yes, Wi-Fi is free for guests in all rooms.",
      "category": "faq_property_ai",
      "question": "Is Wi-Fi free for guests staying at [hotel_name]?",
      "question_id": "2693424182018824730"
    }
  ],
  "observed_at_ms": 1792518182554,
  "property_id": 6428322,
  "source_url": "https://www.agoda.com/search?hotel=6428322&selectedproperty=6428322"
}
```

### Notes

- Data comes from Agoda through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-faq.json`](../../../catalog/models/agoda/property-faq.json) · Store page: https://www.sandbase.ai/model/agoda/property-faq
