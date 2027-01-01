# AMap API: 10 endpoints with pricing and code examples

Call 10 AMap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`amap/cities`](../models/amap/cities.md) | Discover the adcode of a province or city before calling `suggest_places`, `weather`, `district` or `route_transit`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Fcities#inspect) |
| [`amap/district`](../models/amap/district.md) | Resolve an adcode or district name to its centre and children, or fetch a district boundary. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Fdistrict#inspect) |
| [`amap/place-basic`](../models/amap/place-basic.md) | Validate or resolve POI ids obtained from `suggest_places`, `reverse_geocode` or a pasted amap.com/detail/{poiid} URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Fplace-basic#inspect) |
| [`amap/reverse-geocode`](../models/amap/reverse-geocode.md) | Find the administrative area and city adcode of a coordinate (needed by `weather` and `route_transit`), or the nearest named place. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Freverse-geocode#inspect) |
| [`amap/route-cycling`](../models/amap/route-cycling.md) | Bicycle or e-bike routing inside mainland China. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Froute-cycling#inspect) |
| [`amap/route-driving`](../models/amap/route-driving.md) | Car routing inside mainland China with live traffic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Froute-driving#inspect) |
| [`amap/route-transit`](../models/amap/route-transit.md) | Bus and metro routing inside mainland China, within one city or between nearby cities. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Froute-transit#inspect) |
| [`amap/route-walking`](../models/amap/route-walking.md) | Get pedestrian routes, walking distance, duration, and turn-by-turn navigation polylines in mainland China between origin and destination… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Froute-walking#inspect) |
| [`amap/suggest-places`](../models/amap/suggest-places.md) | Start here to turn a place name, address or category word into POI ids and coordinates for `place_basic`, the route planners,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Fsuggest-places#inspect) |
| [`amap/weather`](../models/amap/weather.md) | Weather for a city or district adcode (from `cities`, `district` or `reverse_geocode`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=amap%2Fweather#inspect) |

## Quick start

[Preview `amap/cities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amap%2Fcities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/cities"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
