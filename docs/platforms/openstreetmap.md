# OpenStreetMap API: 7 endpoints with pricing and code examples

Call 7 OpenStreetMap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openstreetmap/changesets`](../models/openstreetmap/changesets.md) | See who edited an area recently and with which tools; auditing a local copy. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Fchangesets#inspect) |
| [`openstreetmap/element-history`](../models/openstreetmap/element-history.md) | Audit how an element changed over time, or find who last edited it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Felement-history#inspect) |
| [`openstreetmap/geocode`](../models/openstreetmap/geocode.md) | Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary polygon. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Fgeocode#inspect) |
| [`openstreetmap/get-element`](../models/openstreetmap/get-element.md) | Detail for an id returned by `search_elements`, `geocode` or `map_bbox`; `full` for a way or boundary geometry. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Fget-element#inspect) |
| [`openstreetmap/map-bbox`](../models/openstreetmap/map-bbox.md) | A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Fmap-bbox#inspect) |
| [`openstreetmap/notes`](../models/openstreetmap/notes.md) | Find open data-quality reports in an area before or after importing it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Fnotes#inspect) |
| [`openstreetmap/reverse-geocode`](../models/openstreetmap/reverse-geocode.md) | You have a lat/lon and need the OSM object and address there. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=openstreetmap%2Freverse-geocode#inspect) |

## Quick start

[Preview `openstreetmap/changesets` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openstreetmap%2Fchangesets) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/changesets", "bbox": "-51.232,-30.034,-51.229,-30.0315"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
