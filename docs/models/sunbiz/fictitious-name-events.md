# Florida Sunbiz Fictitious Name Events API: pricing, parameters and code examples

`sunbiz/fictitious-name-events` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Inspect the amendments filed against a DBA registration; the detail function's events_filed says whether any exist.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/fictitious-name-events", "registration_number": "G20000029235"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/fictitious-name-events', {'registration_number': 'G20000029235'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("sunbiz/fictitious-name-events", {
  "registration_number": "G20000029235"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "sunbiz/fictitious-name-events", sandbase.Params{
	"registration_number": "G20000029235",
})
```

Same call via the path form: `POST /v1/api/sunbiz/fictitious-name-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `registration_number` | string | yes | Pattern: ^[Gg][0-9]{11}$.  |

## Details

This API returns the filing history and amendment events recorded for a Florida fictitious name registration. It requires a 12-character registration number starting with 'G'. Registrations with no recorded history return an empty events array.

### Use cases

- Audit historical address or legal name amendments filed against a Florida DBA registration.
- Verify whether a fictitious business name has any filed updates before completing background checks.
- Track filing activity timelines for Florida commercial entities operating under fictitious names.
- Inspect amendment records after checking filing flags on the primary fictitious name profile.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/fictitious-name-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"registration_number": "G20000029235"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `registration_number` | string | Yes | Pattern: ^[Gg][0-9]{11}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "events": [],
  "events_filed": null,
  "name": "PRIORITY ONE SIGNS",
  "observed_at_ms": 1797168201664,
  "registration_number": "G20000029235",
  "scope": "Filing history events for one Florida fictitious name registration, as the source lists them; an empty list means the registration shows 'No Filing History'.",
  "source_url": "https://dos.sunbiz.org/scripts/ficidet.exe"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `events_filed` | Indicator noting whether filing history events exist for the registration. |
| `name` | The registered fictitious business name. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the data was retrieved. |
| `registration_number` | The 12-character Florida fictitious name registration identifier. |
| `scope` | A text summary of the coverage and conditions of the returned filing history. |
| `source_url` | The official Florida Sunbiz URL associated with the fictitious name record. |

### Notes

- The registration_number parameter must match the 12-character regex pattern ^[Gg][0-9]{11}$.
- If the registration lists 'No Filing History', the events array returns empty.
- Invalid or nonexistent registration numbers result in a not_found response.
- To view base registration details and check if events exist before querying this endpoint, use [sunbiz/fictitious-name](/apis/sunbiz/fictitious-name).
- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/fictitious-name-events.json`](../../../catalog/models/sunbiz/fictitious-name-events.json) · Store page: https://www.sandbase.ai/model/sunbiz/fictitious-name-events
