# Trip.com API: 6 endpoints with pricing and code examples

Call 6 Trip.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`trip/amenities`](../models/trip/amenities.md) | Read published popular hotel amenities with source charge labels. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trip%2Famenities#inspect) |
| [`trip/destinations`](../models/trip/destinations.md) | List linked hotel city directories from the public hotels landing page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trip%2Fdestinations#inspect) |
| [`trip/hotel`](../models/trip/hotel.md) | Read hotel identity, street address, description and published property facts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trip%2Fhotel#inspect) |
| [`trip/hotels`](../models/trip/hotels.md) | List featured hotel profiles from a known city directory. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trip%2Fhotels#inspect) |
| [`trip/policies`](../models/trip/policies.md) | Read published property policy sections including check-in/out, children, pets and fees when present. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trip%2Fpolicies#inspect) |
| [`trip/rooms`](../models/trip/rooms.md) | Read published room types, bed descriptions and room features. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=trip%2Frooms#inspect) |

## Quick start

[Preview `trip/amenities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=trip%2Famenities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trip/amenities", "url": "https://www.trip.com/hotels/tokyo-hotel-detail-129054778/koko-hotel-tokyo-nishikasai/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
