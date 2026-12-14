# Resident Advisor Areas API: pricing, parameters and code examples

`resident-advisor/areas` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API resolves cities and regions into Resident Advisor geographic areas. It accepts either a free-text search string or an exact lookup using a two-letter country code and area URL name. Responses provide the numeric area identifier, IANA time zone, country details, local currency, geographic coordinates, and active event and venue counts.

### Use cases

- Retrieve the numeric area ID required to filter listings in the [resident-advisor/events](/apis/resident-advisor/events) API.
- Resolve Resident Advisor event URLs like `/events/de/berlin` into structured location metadata.
- Identify the IANA time zone and currency code associated with a specific city or region.
- Evaluate local music scene activity using total listed event and venue counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/areas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "berlin"}'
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
  "areas": [
    {
      "country": {
        "code": "DE",
        "currency": "EUR",
        "name": "Germany"
      },
      "events_count": 1466,
      "id": "34",
      "is_country": false,
      "latitude": 52.521819,
      "longitude": 13.401549,
      "name": "Berlin",
      "source_url": "https://ra.co/events/de/berlin",
      "timezone": "Europe/Berlin",
      "url_name": "berlin",
      "venues_count": 2150
    }
  ],
  "count": 1,
  "observed_at_ms": 1797262574208,
  "query": "berlin"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `areas[].id` | The internal Resident Advisor area identifier, returned as a numeric string. |
| `areas[].name` | The standard display name of the city or region. |
| `areas[].url_name` | The URL slug for the area as used in Resident Advisor web paths. |
| `areas[].timezone` | The IANA time zone string representing the area, such as Europe/Berlin. |
| `areas[].country.code` | The two-letter ISO country code where the area is located. |
| `areas[].country.currency` | The three-letter currency code used within the area's country. |
| `areas[].latitude` | The approximate latitude of the area in decimal degrees. |
| `areas[].events_count` | The total number of events listed for this area. |
| `areas[].venues_count` | The total number of venues indexed for this area. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the area data was retrieved. |

### Notes

- You can search flexibly using `query`, or perform an exact lookup by specifying both `country_code` and `url_name`.
- `url_name` cannot be queried alone and requires an accompanying two-letter `country_code`.
- Use the returned `areas[].id` string as the area filter when querying the [resident-advisor/events](/apis/resident-advisor/events) endpoint.
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/areas.json`](../../../catalog/models/resident-advisor/areas.json) · Store page: https://www.sandbase.ai/model/resident-advisor/areas
