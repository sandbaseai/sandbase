# Resident Advisor Areas API: pricing, parameters and code examples

`resident-advisor/areas` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/areas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/areas', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/areas", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/areas", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/resident-advisor/areas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | City or region name to search, e.g. `berlin`, `new york`, `london`.  |
| `url_name` | string |  | RA area url name, e.g. `newyorkcity`, `berlin`. Requires `country_code`. Pattern: ^[a-z0-9-]{1,60}$.  |
| `country_code` | string |  | RA country url code, e.g. `us`, `de`, `uk`. Pattern: ^[A-Za-z]{2}$.  |

## Details

Resolve a city or region to Resident Advisor areas: free-text search (`query`) or exact lookup by the area's url name and country code as they appear in `https://ra.co/events/{country}/{area}`. Returns each area's RA id, IANA time zone, country and currency, and the counts of listed events and venues.

### When to use

First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/areas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country_code` | string | No | RA country url code, e.g. `us`, `de`, `uk`. Pattern: ^[A-Za-z]{2}$. |
| `query` | string | No | City or region name to search, e.g. `berlin`, `new york`, `london`. |
| `url_name` | string | No | RA area url name, e.g. `newyorkcity`, `berlin`. Requires `country_code`. Pattern: ^[a-z0-9-]{1,60}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b6b76af4070ad06e1defd57ae0d85943b1bad69ebb398d3a955da583b9eef588",
      "capability": "events/areas",
      "error": {
        "code": "missing_option",
        "message": "events/areas requires one of query or url_name or country_code.",
        "status": 400
      },
      "feedbackRef": "abGIwhJmqTT",
      "feedbackToken": "v1.WyJiNmI3NmFmNDA3MGFkMDZlMWRlZmQ1N2FlMGQ4NTk0M2IxYmFkNjllYmIzOThkM2E5NTVkYTU4M2I5ZWVmNTg4IiwicmEtY28iLCJldmVudHMvYXJlYXMiLDE3OTcxNjgxOTBd.fxKXjSy0Cy4PY4hEJ...",
      "provider": "ra-co"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Resident Advisor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/areas.json`](../../../catalog/models/resident-advisor/areas.json) · Store page: https://www.sandbase.ai/model/resident-advisor/areas
