# Companies House Name Availability API: pricing, parameters and code examples

`companies-house/name-availability` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read the source name-conflict check.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/name-availability", "name": "SANDBASE TEST LTD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/name-availability', {'name': 'SANDBASE TEST LTD'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("companies-house/name-availability", {
  "name": "SANDBASE TEST LTD"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "companies-house/name-availability", sandbase.Params{
	"name": "SANDBASE TEST LTD",
})
```

Same call via the path form: `POST /v1/api/companies-house/name-availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string | yes | Name.  |

## Details

Read the source name-conflict check. No exact match does not guarantee registration.

### When to use

Read the source name-conflict check. No exact match does not guarantee registration.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/name-availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "SANDBASE TEST LTD"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `name` | string | Yes | Name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "message": "No exact company name matches found for \"SANDBASE TEST LTD\"",
  "observed_at_ms": 1797128930669,
  "outcome": "no_exact_match",
  "query": "SANDBASE TEST LTD",
  "records": [],
  "registration_guaranteed": false,
  "returned": 0,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company-name-availability?q=SANDBASE+TEST+LTD",
  "state": "empty"
}
```

### Notes

- Data comes from Companies House through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/name-availability.json`](../../../catalog/models/companies-house/name-availability.json) · Store page: https://www.sandbase.ai/model/companies-house/name-availability
