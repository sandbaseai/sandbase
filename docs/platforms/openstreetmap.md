# OpenStreetMap API: 7 endpoints with pricing and code examples

Call 7 OpenStreetMap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`openstreetmap/changesets`](../models/openstreetmap/changesets.md) | See who edited an area recently and with which tools; auditing a local copy. | about $0.01 per call |
| [`openstreetmap/element-history`](../models/openstreetmap/element-history.md) | Audit how an element changed over time, or find who last edited it. | about $0.01 per call |
| [`openstreetmap/geocode`](../models/openstreetmap/geocode.md) | Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary polygon. | about $0.01 per call |
| [`openstreetmap/get-element`](../models/openstreetmap/get-element.md) | Detail for an id returned by `search_elements`, `geocode` or `map_bbox`; `full` for a way or boundary geometry. | about $0.01 per call |
| [`openstreetmap/map-bbox`](../models/openstreetmap/map-bbox.md) | A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`. | about $0.01 per call |
| [`openstreetmap/notes`](../models/openstreetmap/notes.md) | Find open data-quality reports in an area before or after importing it. | about $0.01 per call |
| [`openstreetmap/reverse-geocode`](../models/openstreetmap/reverse-geocode.md) | You have a lat/lon and need the OSM object and address there. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/changesets"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
