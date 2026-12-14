# Delaware Corporations Entity API: pricing, parameters and code examples

`delaware-corps/entity` · data API · Delaware Division of Corporations · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a Delaware file number (from `search` or a filing) and need the registration record and registered agent.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "delaware-corps/entity", "file_number": "6872331"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('delaware-corps/entity', {'file_number': '6872331'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("delaware-corps/entity", {
  "file_number": "6872331"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "delaware-corps/entity", sandbase.Params{
	"file_number": "6872331",
})
```

Same call via the path form: `POST /v1/api/delaware-corps/entity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `file_number` | string | yes | Delaware file number, digits only (e.g. 6872331). Pattern: ^[0-9]{1,10}$.  |

## Details

This API retrieves public entity details and registered agent information for a Delaware business using its state file number. It returns the legal name, formation date, entity classification, residency, and the registered agent's address and phone number. It requires a single numeric Delaware file number.

### Use cases

- Look up a Delaware registered agent's service-of-process address and phone number.
- Verify the legal name, entity kind, and formation date during onboarding or KYC checks.
- Fetch full company profile details after finding a file number via search.
- Confirm whether a Delaware business is registered as a domestic or foreign entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/delaware-corps/entity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"file_number": "6872331"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `file_number` | string | Yes | Delaware file number, digits only (e.g. 6872331). Pattern: ^[0-9]{1,10}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "file_number": "6872331",
  "incorporation_date": "6/22/2022",
  "incorporation_date_format": "M/D/YYYY",
  "kind": "Corporation",
  "name": "SIDEGUIDE TECHNOLOGIES INC.",
  "observed_at_ms": 1797196893937,
  "registered_agent": {
    "address": "850 NEW BURTON ROAD SUITE 201",
    "city": "DOVER",
    "county": "Kent",
    "name": "COGENCY GLOBAL INC.",
    "phone": "800-483-1140",
    "postal_code": "19904",
    "state": "DE"
  },
  "residency": "Domestic",
  "source": "https://icis.corp.delaware.gov/ecorp/entitysearch/NameSearch.aspx",
  "state": "DELAWARE",
  "status_included": false,
  "type": "General"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `file_number` | The numeric Delaware state registration file number. |
| `incorporation_date` | The date the entity was incorporated or formed, formatted as M/D/YYYY. |
| `kind` | The broad statutory classification of the entity, such as Corporation. |
| `type` | The sub-type classification under the entity kind, such as General. |
| `name` | The official legal name of the entity as recorded with Delaware. |
| `residency` | The jurisdictional classification of the entity, such as Domestic or Foreign. |
| `registered_agent.name` | The legal name of the appointed registered agent. |
| `registered_agent.address` | The street address for the registered agent's office. |
| `registered_agent.phone` | The contact phone number for the registered agent. |
| `status_included` | A boolean indicating whether paid franchise tax and good-standing status fields are included in the response. |

### Notes

- The `file_number` parameter must be numeric digits only, matching the pattern `^[0-9]{1,10}$`.
- If no matching registration is found for the given file number, the request fails with a `not_found` error.
- This endpoint returns public entity and agent details only; it does not include franchise tax records or certified filing histories.
- If you do not know the file number, look up the entity by name using [delaware-corps/search](/apis/delaware-corps/search).
- Data comes from Delaware Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/delaware-corps/entity.json`](../../../catalog/models/delaware-corps/entity.json) · Store page: https://www.sandbase.ai/model/delaware-corps/entity
