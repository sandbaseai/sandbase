# Georgia Corporations Get Name History API: pricing, parameters and code examples

`georgia-sos/get-name-history` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

With a business_id from search_businesses, to see the entity's former names.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/get-name-history", "business_id": "567669"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/get-name-history', {'business_id': '567669'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("georgia-sos/get-name-history", {
  "business_id": "567669"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "georgia-sos/get-name-history", sandbase.Params{
	"business_id": "567669",
})
```

Same call via the path form: `POST /v1/api/georgia-sos/get-name-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `business_id` | string | yes | The site's internal numeric business id from search_businesses. Pattern: ^[0-9]{1,12}$.  |

## Details

Name change history of one entity (POST /BusinessSearch/NameChangeHistory): filing number, old name, new name, filing date and effective date per change. Most entities have none, which is a valid empty list; an unknown business_id is reported as not_found (the site renders the same empty grid for it, so an empty grid is re-checked against the entity record).

### When to use

With a business_id from search_businesses, to see the entity's former names.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/get-name-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"business_id": "567669"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_id` | string | Yes | The site's internal numeric business id from search_businesses. Pattern: ^[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_id": "567669",
  "name_changes": [],
  "observed_at_ms": 1797167795885,
  "source_url": "https://ecorp.sos.ga.gov/BusinessSearch/NameChangeHistory"
}
```

### Notes

- Data comes from Georgia Corporations through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/get-name-history.json`](../../../catalog/models/georgia-sos/get-name-history.json) · Store page: https://www.sandbase.ai/model/georgia-sos/get-name-history
