# Firecrawl Maps Directions API: pricing, parameters and code examples

`firecrawl/maps-directions` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Routes between two addresses, place names, or coordinate pairs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/maps-directions", "destination": "Golden Gate Park, San Francisco, CA", "origin": "Ferry Building, San Francisco, CA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/maps-directions', {'destination': 'Golden Gate Park, San Francisco, CA', 'origin': 'Ferry Building, San Francisco, CA'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("firecrawl/maps-directions", {
  "destination": "Golden Gate Park, San Francisco, CA",
  "origin": "Ferry Building, San Francisco, CA"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "firecrawl/maps-directions", sandbase.Params{
	"destination": "Golden Gate Park, San Francisco, CA",
	"origin": "Ferry Building, San Francisco, CA",
})
```

Same call via the path form: `POST /v1/api/firecrawl/maps-directions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mode` | string |  | Mode.  |
| `origin` | string | yes | Address, place name, or latitude,longitude. Include city/country to disambiguate. Pattern: ^[^!\x00-\x1f\x7f-\x9f]+$.  |
| `country` | string |  | Two-letter country code (gl) that place names are resolved in, e.g. gb, ie, de. Default us: a bare name such as 'Holiday Inn Express Andover' resolves to a US place unless country names another country. Pattern:…  |
| `language` | string |  | Language of resolved place names and instructions (hl), e.g. en, de, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$.  |
| `destination` | string | yes | Destination address, place name, or latitude,longitude. Pattern: ^[^!\x00-\x1f\x7f-\x9f]+$.  |
| `arrival_time` | string |  | Arrive by this time: ISO 8601 with a UTC offset or Unix seconds. Driving and transit only; not with departure_time. Pattern: ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z\|[+-]\d{2}:?\d{2})$.  |
| `departure_time` | string |  | Leave at this time instead of now: ISO 8601 with a UTC offset (2026-10-30T08:00:00-07:00) or Unix seconds. Driving and transit only; not with arrival_time. Pattern:…  |

## Details

This API calculates routes between an origin and destination specified as addresses, place names, or latitude/longitude coordinates. It supports driving, walking, bicycling, and transit modes, returning alternative routes with distances, durations, turn-by-turn steps, and traffic-aware estimates. Optional parameters allow setting a specific departure or arrival time, region country code, and output language.

### Use cases

- Calculating driving times and alternate paths across town for logistics dispatching.
- Displaying step-by-step navigation instructions between two landmarks in a travel application.
- Estimating transit departure schedules, connection details, and transfers for commuters.
- Comparing typical traffic ranges against base driving durations for scheduled trips.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/maps-directions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Golden Gate Park, San Francisco, CA", "origin": "Ferry Building, San Francisco, CA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `arrival_time` | string | No | Arrive by this time: ISO 8601 with a UTC offset or Unix seconds. Driving and transit only; not with departure_time. Pattern: ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z/[+-]\d{2}:?\d{2})$. |
| `country` | string | No | Two-letter country code (gl) that place names are resolved in, e.g. gb, ie, de. Default us: a bare name such as 'Holiday Inn Express Andover' resolves to a US place unless country names another country. Pattern: ^[A-Za-z]{2}$. |
| `departure_time` | string | No | Leave at this time instead of now: ISO 8601 with a UTC offset (2026-10-30T08:00:00-07:00) or Unix seconds. Driving and transit only; not with arrival_time. Pattern: ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z/[+-]\d{2}:?\d{2})$. |
| `destination` | string | Yes | Destination address, place name, or latitude,longitude. Pattern: ^[^!\x00-\x1f\x7f-\x9f]+$. |
| `language` | string | No | Language of resolved place names and instructions (hl), e.g. en, de, pt-BR. Default en. Pattern: ^[a-z]{2,3}(-[A-Za-z]{2,4})?$. |
| `mode` | string | No | Mode. |
| `origin` | string | Yes | Address, place name, or latitude,longitude. Include city/country to disambiguate. Pattern: ^[^!\x00-\x1f\x7f-\x9f]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 3,
  "destination": "Golden Gate Park, San Francisco, CA",
  "mode": "driving",
  "observed_at_ms": 1797128941632,
  "origin": "Ferry Building, San Francisco, CA",
  "requested_time": null,
  "resolved_destination": {
    "feature_id": "0x808587726045f763:0x71be8b68ef3ba730",
    "latitude": 37.7689203,
    "longitude": -122.482977,
    "name": "Golden Gate Park, San Francisco, CA",
    "place_id": "ChIJY_dFYHKHhYARMKc772iLvnE"
  },
  "resolved_origin": {
    "feature_id": "0x808580668e8f3159:0x6cf7a313d6a53ec7",
    "latitude": 37.7954425,
    "longitude": -122.3936136,
    "name": "Ferry Building, 1 Ferry Building, San Francisco, CA 94105",
    "place_id": "ChIJWTGPjmaAhYARxz6l1hOj92w"
  },
  "routes": [
    {
      "distance_meters": 11577,
      "distance_text": "7.2 miles",
      "duration_seconds": 1496,
      "duration_text": "25 min",
      "estimated_arrival": null,
      "estimated_departure": null,
      "scheduled_arrival": null,
      "scheduled_departure": null,
      "steps": [
        {
          "distance_meters": 1649,
          "distance_text": "1.0 mi",
          "duration_seconds": 284,
          "duration_text": "5 min",
          "instruction": "Head northwest on The Embarcadero S",
          "mode": "driving",
          "notes": [
            "Parts of this road may be closed at certain times or days"
          ],
          "transit": null
        }
      ],
      "summary": "CA-1",
      "traffic": {
        "arrival": null,
        "departure": null,
        "duration_seconds": 1625,
        "duration_text": "27 min",
        "typical_max_seconds": 2659,
        "typical_min_seconds": 1250,
        "typical_text": "21–44 min"
      },
      "transfers": 0
    }
  ],
  "source_url": "https://maps.firecrawl.dev/directions?origin=Ferry+Building%2C+San+Francisco%2C+CA&destination=Golden+Gate+Park%2C+San+Francisco%2C+CA&mode=driving",
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of route alternatives returned in the routes array. |
| `resolved_origin.name` | The resolved full name and address for the requested origin location. |
| `resolved_destination.latitude` | The resolved destination latitude as a floating-point coordinate. |
| `routes[].distance_meters` | The total path distance for the route alternative, measured in meters. |
| `routes[].duration_seconds` | The total estimated travel time for the route alternative, in seconds. |
| `routes[].summary` | A brief text label naming the primary road or highway used in the route. |
| `routes[].steps[].instruction` | The human-readable turn-by-turn navigation instruction for a specific route segment. |
| `routes[].traffic.duration_seconds` | The driving duration adjusted for live or typical traffic conditions, expressed in seconds. |
| `routes[].traffic.typical_text` | The expected duration range under typical traffic conditions as a formatted text string. |

### Notes

- Intermediate waypoints, toll or fare amounts, and live GPS turn tracking are not supported.
- Parameters `departure_time` and `arrival_time` are mutually exclusive and apply only to driving and transit modes; arrival times cannot be combined with departure schedules.
- If no path is found, the endpoint returns an empty `routes: []` array, while unresolvable or contradictory addresses fail with an `invalid_input` error.
- Data comes from Firecrawl Maps and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/maps-directions.json`](../../../catalog/models/firecrawl/maps-directions.json) · Store page: https://www.sandbase.ai/model/firecrawl/maps-directions
